# -*- coding: utf-8 -*-
"""Clima, viento y lluvia para el Point.

Los datos salen de Open-Meteo, que sirve los mismos modelos numéricos que
muestran Windguru y Windy (ECMWF, GFS, ICON). Se piden dos modelos en
paralelo para poder mostrar el grado de acuerdo: cuando ECMWF y GFS no se
parecen, el pronóstico es poco confiable y conviene mirar Windy antes de
salir.

El agua: en un río no hay boyas ni modelo marino que sirva. La temperatura se
estima con inercia térmica —el agua sigue al aire pero amortiguada, con unos
tres días de retraso—, que es la aproximación estándar cuando no hay sensor.
"""

import json
import math
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta

from . import config, util

VARIABLES = [
    "temperature_2m",
    "precipitation",
    "precipitation_probability",
    "pressure_msl",
    "cloud_cover",
    "wind_speed_10m",
    "wind_gusts_10m",
    "wind_direction_10m",
    "weather_code",
]

DIARIAS = [
    "sunrise", "sunset", "precipitation_sum",
    "temperature_2m_max", "temperature_2m_min", "wind_speed_10m_max",
]

# Constante de tiempo del agua: cuánto tarda en seguir al aire (horas).
TAU_AGUA = 72.0

TIEMPO = {
    0: ("Despejado", "sol"),
    1: ("Mayormente despejado", "sol"),
    2: ("Parcialmente nublado", "sol-nubes"),
    3: ("Nublado", "nubes"),
    45: ("Niebla", "niebla"),
    48: ("Niebla con escarcha", "niebla"),
    51: ("Llovizna débil", "llovizna"),
    53: ("Llovizna", "llovizna"),
    55: ("Llovizna fuerte", "llovizna"),
    56: ("Llovizna helada", "llovizna"),
    57: ("Llovizna helada fuerte", "llovizna"),
    61: ("Lluvia débil", "lluvia"),
    63: ("Lluvia", "lluvia"),
    65: ("Lluvia fuerte", "lluvia"),
    66: ("Lluvia helada", "lluvia"),
    67: ("Lluvia helada fuerte", "lluvia"),
    71: ("Nieve débil", "nieve"),
    73: ("Nieve", "nieve"),
    75: ("Nieve fuerte", "nieve"),
    77: ("Granos de nieve", "nieve"),
    80: ("Chaparrones débiles", "lluvia"),
    81: ("Chaparrones", "lluvia"),
    82: ("Chaparrones fuertes", "lluvia"),
    85: ("Chaparrones de nieve", "nieve"),
    86: ("Chaparrones de nieve fuertes", "nieve"),
    95: ("Tormenta", "tormenta"),
    96: ("Tormenta con granizo", "tormenta"),
    99: ("Tormenta fuerte con granizo", "tormenta"),
}


def describir_tiempo(codigo):
    return TIEMPO.get(codigo, ("Sin dato", "nubes"))


def _serie(dic, nombre, modelo):
    """Serie de una variable para un modelo (Open-Meteo le agrega el sufijo)."""
    clave = "%s_%s" % (nombre, modelo)
    if clave in dic:
        return dic[clave]
    return dic.get(nombre)


def _pedir_json(url, params):
    txt = util.http_get(util.url_con(url, **params), timeout=30)
    try:
        return json.loads(txt)
    except ValueError as e:
        raise util.ErrorFuente("Respuesta ilegible de %s: %s" % (url, e))


def _agua_estimada():
    """Temperatura del agua por inercia térmica, hora por hora.

    Se toma la temperatura del aire de las dos últimas semanas y las que
    vienen, y se pasa por un filtro de primer orden: el agua arranca en la
    temperatura del aire y la sigue cada vez más despacio. Con TAU_AGUA de
    72 h el resultado queda parecido a lo que mide una boya de río.
    """
    datos = _pedir_json(config.CLIMA_URL, {
        "latitude": config.LUGAR["lat"],
        "longitude": config.LUGAR["lon"],
        "hourly": "temperature_2m",
        "past_days": 15,
        "forecast_days": 7,
        "timezone": config.LUGAR["tz"],
    })
    horas = (datos.get("hourly") or {}).get("time") or []
    temps = (datos.get("hourly") or {}).get("temperature_2m") or []
    pares = [(t, v) for t, v in zip(horas, temps) if v is not None]
    if len(pares) < 48:
        return {}

    agua = None
    anterior = None
    salida = {}
    for marca, aire in pares:
        t = datetime.fromisoformat(marca)
        if agua is None:
            agua = float(aire)
        else:
            dt_h = (t - anterior).total_seconds() / 3600.0
            dt_h = util.limitar(dt_h, 0.0, 24.0)
            paso = 1.0 - math.exp(-dt_h / TAU_AGUA)
            agua += (float(aire) - agua) * paso
        anterior = t
        salida[marca] = round(agua, 1)
    return salida


def cargar(forzar=False):
    """Serie horaria consolidada + resumen diario, con caché."""
    def productor():
        principal = config.MODELOS[0]
        alterno = config.MODELOS[1] if len(config.MODELOS) > 1 else None

        with ThreadPoolExecutor(max_workers=2) as pool:
            futuro_clima = pool.submit(_pedir_json, config.CLIMA_URL, {
                "latitude": config.LUGAR["lat"],
                "longitude": config.LUGAR["lon"],
                "hourly": ",".join(VARIABLES),
                "daily": ",".join(DIARIAS),
                "models": ",".join(config.MODELOS),
                "forecast_days": 7,
                "timezone": config.LUGAR["tz"],
                "wind_speed_unit": "kmh",
            })
            futuro_agua = pool.submit(_agua_estimada)
            clima = futuro_clima.result()
            try:
                agua_por_hora = futuro_agua.result()
            except Exception:  # noqa: BLE001 - sin agua se sigue igual
                agua_por_hora = {}

        h = clima["hourly"]
        tiempos = h["time"]

        horas = []
        for i, t in enumerate(tiempos):
            presion = _val(_serie(h, "pressure_msl", principal), i)
            presion_prev = (_val(_serie(h, "pressure_msl", principal), i - 3)
                            if i >= 3 else presion)
            tendencia = (round(presion - presion_prev, 1)
                         if presion is not None and presion_prev is not None
                         else None)
            codigo = _val(_serie(h, "weather_code", principal), i)
            desc, icono = describir_tiempo(int(codigo) if codigo is not None else -1)
            fila = {
                "t": t,
                "temp": _val(_serie(h, "temperature_2m", principal), i),
                "lluvia": _val(_serie(h, "precipitation", principal), i),
                "prob_lluvia": _val(
                    _serie(h, "precipitation_probability", principal), i),
                "presion": presion,
                "tendencia": tendencia,
                "nubes": _val(_serie(h, "cloud_cover", principal), i),
                "viento": _val(_serie(h, "wind_speed_10m", principal), i),
                "rafaga": _val(_serie(h, "wind_gusts_10m", principal), i),
                "dir": _val(_serie(h, "wind_direction_10m", principal), i),
                "codigo": codigo,
                "cielo": desc,
                "icono": icono,
                "agua": agua_por_hora.get(t),
            }
            if alterno:
                fila["viento_alt"] = _val(
                    _serie(h, "wind_speed_10m", alterno), i)
                fila["rafaga_alt"] = _val(
                    _serie(h, "wind_gusts_10m", alterno), i)
                fila["dir_alt"] = _val(
                    _serie(h, "wind_direction_10m", alterno), i)
                fila["lluvia_alt"] = _val(
                    _serie(h, "precipitation", alterno), i)
            horas.append(fila)

        d = clima["daily"]
        diario = []
        for i, fecha in enumerate(d["time"]):
            diario.append({
                "fecha": fecha,
                "amanecer": _val(_serie(d, "sunrise", principal), i),
                "atardecer": _val(_serie(d, "sunset", principal), i),
                "lluvia_total": _val(_serie(d, "precipitation_sum", principal), i),
                "tmax": _val(_serie(d, "temperature_2m_max", principal), i),
                "tmin": _val(_serie(d, "temperature_2m_min", principal), i),
                "viento_max": _val(_serie(d, "wind_speed_10m_max", principal), i),
                "lluvia_total_alt": (
                    _val(_serie(d, "precipitation_sum", alterno), i)
                    if alterno else None),
            })

        acuerdo = _acuerdo(horas)
        return {
            "actualizado": datetime.now(util.zona()).isoformat(),
            "modelos": config.MODELOS,
            "elevacion_m": clima.get("elevation"),
            "agua_estimada": True,
            "horas": horas,
            "diario": diario,
            "acuerdo": acuerdo,
        }

    datos, meta = util.obtener("clima", config.TTL["clima"], productor, forzar)
    return datos, meta


def _val(lista, i):
    if lista is None or i < 0 or i >= len(lista):
        return None
    return lista[i]


def _acuerdo(horas):
    """Cuánto coinciden los modelos en las próximas 48 h de viento."""
    pares = [(h["viento"], h.get("viento_alt")) for h in horas[:48]
             if h.get("viento") is not None and h.get("viento_alt") is not None]
    if not pares:
        return {"texto": "sin comparación", "dif_kmh": None, "nivel": "desconocido"}
    dif = sum(abs(a - b) for a, b in pares) / len(pares)
    if dif < 4:
        nivel, texto = "alta", "Los modelos coinciden: pronóstico estable"
    elif dif < 9:
        nivel, texto = "media", "Coinciden a grandes rasgos"
    else:
        nivel, texto = "baja", "Los modelos discrepan: tomalo con pinzas"
    return {"texto": texto, "dif_kmh": round(dif, 1), "nivel": nivel}


def hora_actual(clima, ahora):
    """Fila horaria más cercana al instante dado."""
    if not clima or not clima.get("horas"):
        return None
    mejor, mejor_dif = None, None
    for h in clima["horas"]:
        try:
            t = datetime.fromisoformat(h["t"])
        except ValueError:
            continue
        if t.tzinfo is None:
            t = t.replace(tzinfo=ahora.tzinfo)
        dif = abs((t - ahora).total_seconds())
        if mejor_dif is None or dif < mejor_dif:
            mejor, mejor_dif = h, dif
    return mejor


def siguiente(clima, ahora, horas=48):
    """Filas desde la hora actual hacia adelante."""
    salida = []
    for h in clima.get("horas", []):
        try:
            t = datetime.fromisoformat(h["t"])
        except ValueError:
            continue
        if t.tzinfo is None:
            t = t.replace(tzinfo=ahora.tzinfo)
        if t >= ahora - timedelta(hours=1):
            salida.append(h)
        if len(salida) >= horas:
            break
    return salida