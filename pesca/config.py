# -*- coding: utf-8 -*-
"""Configuración central del tablero «El Point de Carlos».

Todo lo que suele cambiar (lugar, fuentes, pesos del modelo) vive acá.
"""

import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR_DATOS = os.path.join(RAIZ, "datos")
DIR_CACHE = os.path.join(DIR_DATOS, "cache")
DIR_WEB = os.path.join(RAIZ, "docs")

# ---------------------------------------------------------------------------
# Lugar
# ---------------------------------------------------------------------------
# El punto es la costa entrerriana del Río Uruguay, frente a las islas, aguas
# arriba de Gualeguaychú. Los modelos meteorológicos tienen celdas de 2 a 9 km:
# moverse un par de kilómetros no cambia el pronóstico.
LUGAR = {
    "nombre": "El Point de Carlos",
    "corto": "El Point",
    "detalle": "Río Uruguay · frente a Gualeguaychú",
    "rio": "Río Uruguay",
    "lat": -33.0340,
    "lon": -58.1407,
    "tz": "America/Argentina/Cordoba",
    "tz_offset_h": -3,
}

# Hacia dónde está el agua abierta desde la costa (grados, rumbo).
# La costa mira al este: el canal principal del Uruguay queda de ese lado.
RUMBO_AGUA = 85.0

# ---------------------------------------------------------------------------
# Fuentes
# ---------------------------------------------------------------------------
CLIMA_URL = "https://api.open-meteo.com/v1/forecast"

# Modelos que se comparan. El primero es el principal.
MODELOS = ["ecmwf_ifs025", "gfs_seamless"]

# Caudal del río: modelo hidrológico GloFAS, servido por Open-Meteo.
RIO_URL = "https://flood-api.open-meteo.com/v1/flood"
RIO_VARIABLES = ("river_discharge,river_discharge_median,"
                 "river_discharge_max,river_discharge_min")

RIOS = {
    "fuente": "GloFAS (Open-Meteo)",
    "nota": "El caudal sale de un modelo hidrológico global (GloFAS), no de un "
            "hidrómetro local. Sirve para ver si el río viene de bajante, "
            "parejo o de crecida y cuánta corriente baja; el número exacto "
            "puede diferir de la regla del puerto.",
    "url": "https://flood-api.open-meteo.com/v1/flood",
    "url_ref": "https://www.open-meteo.com/en/docs/flood-api",
}

NOTICIAS = {
    "consultas": [
        "pesca Gualeguaychú",
        "dorado Gualeguaychú",
        "surubí río Uruguay",
        "pesca río Uruguay",
        "pesca Concepción del Uruguay",
        "pesca Colón Entre Ríos",
    ],
    # Ventana de recencia que se le agrega a cada búsqueda.
    "ventana": "when:180d",
    "idioma": "es-419",
    "pais": "AR",
}

ENLACES = [
    {"titulo": "Windy — Río Uruguay",
     "url": "https://www.windy.com/?-33.034,-58.141,10"},
    {"titulo": "Windguru — Gualeguaychú",
     "url": "https://www.windguru.cz/"},
    {"titulo": "Caudal del río (Open-Meteo / GloFAS)",
     "url": ("https://flood-api.open-meteo.com/v1/flood?latitude=-33.034"
             "&longitude=-58.141&daily=river_discharge&past_days=30"
             "&forecast_days=14")},
    {"titulo": "Noticias de pesca en Gualeguaychú (Google)",
     "url": ("https://news.google.com/search?q=pesca%20gualeguaychu"
             "&hl=es-419&gl=AR&ceid=AR:es-419")},
]

# ---------------------------------------------------------------------------
# Ventanas de caché (segundos)
# ---------------------------------------------------------------------------
TTL = {
    "clima": 15 * 60,
    "rio": 60 * 60,
    "noticias": 45 * 60,
}

# ---------------------------------------------------------------------------
# Modelo de pique
# ---------------------------------------------------------------------------
# Cada factor devuelve un puntaje entre -1 y +1. El total es:
#   pique = 50 + 50 * suma(peso_i * factor_i)
# Los pesos se normalizan solos, así que no hace falta que sumen 1.
FACTORES = [
    ("viento", "Fuerza del viento"),
    ("direccion", "Dirección del viento"),
    ("presion", "Presión y su tendencia"),
    ("lluvia", "Lluvia"),
    ("luna", "Fase lunar"),
    ("corriente", "Corriente del río"),
    ("agua", "Temperatura del agua"),
    ("hora", "Hora del día"),
    ("solunar", "Períodos solunares"),
]

PESOS_BASE = {
    "viento": 0.18,
    "direccion": 0.12,
    "presion": 0.11,
    "lluvia": 0.09,
    "luna": 0.12,
    "corriente": 0.19,
    "agua": 0.10,
    "hora": 0.05,
    "solunar": 0.04,
}

# Cada especie ajusta pesos y rangos. "agua_opt" es la temperatura del agua
# (°C) donde la especie está más activa; "agua_tol" cuánto se banca de desvío.
ESPECIES = {
    "mixto": {
        "nombre": "Mixto (lo que haya)",
        "agua_opt": (18.0, 24.0),
        "agua_tol": 7.0,
        "pesos": {},
    },
    "dorado": {
        "nombre": "Dorado",
        "agua_opt": (20.0, 28.0),
        "agua_tol": 6.0,
        # Depredador de corriente: la crecida le arrastra comida y le enturbia
        # el agua, que es justo lo que necesita para cazar.
        "pesos": {"corriente": 0.24, "viento": 0.15, "agua": 0.13,
                  "lluvia": 0.07, "direccion": 0.07},
    },
    "surubi": {
        "nombre": "Surubí",
        "agua_opt": (20.0, 27.0),
        "agua_tol": 6.0,
        # De fondo y de canal: depende del caudal y de la turbiedad.
        "pesos": {"corriente": 0.25, "agua": 0.13, "viento": 0.12,
                  "presion": 0.10},
    },
    "pati": {
        "nombre": "Patí",
        "agua_opt": (18.0, 26.0),
        "agua_tol": 6.0,
        "nocturno": True,
        # De fondo y nocturno: la corriente le trae comida de noche.
        "pesos": {"hora": 0.13, "luna": 0.11, "corriente": 0.21,
                  "direccion": 0.07},
    },
    "bagre": {
        "nombre": "Bagre amarillo",
        "agua_opt": (17.0, 25.0),
        "agua_tol": 6.0,
        "nocturno": True,
        # Aguanta turbiedad y se mueve de noche; la lluvia leve lo activa.
        "pesos": {"hora": 0.12, "lluvia": 0.08, "luna": 0.09,
                  "corriente": 0.16, "direccion": 0.07},
    },
    "boga": {
        "nombre": "Boga",
        "agua_opt": (18.0, 25.0),
        "agua_tol": 6.0,
        # Cardumen al pie de la barranca: come cuando la corriente arrastra.
        "pesos": {"corriente": 0.22, "agua": 0.13, "direccion": 0.09,
                  "hora": 0.06},
    },
    "sabalo": {
        "nombre": "Sábalo",
        "agua_opt": (16.0, 24.0),
        "agua_tol": 7.0,
        # Pez de cardumen: depende de la correntada.
        "pesos": {"corriente": 0.26, "viento": 0.13, "luna": 0.09,
                  "agua": 0.11},
    },
    "pejerrey": {
        "nombre": "Pejerrey",
        "agua_opt": (12.0, 19.0),
        "agua_tol": 5.0,
        # Le gusta el agua clara y fresca: la crecida lo corre de la costa.
        "pesos": {"corriente": 0.20, "direccion": 0.15, "agua": 0.15,
                  "lluvia": 0.11, "viento": 0.21},
    },
    "tararira": {
        "nombre": "Tararira",
        "agua_opt": (20.0, 28.0),
        "agua_tol": 6.0,
        # Es de aguas quietas: busca remansos y bañados, no el canal.
        "pesos": {"corriente": 0.24, "viento": 0.22, "hora": 0.08,
                  "presion": 0.10},
    },
}

ESPECIE_POR_DEFECTO = "mixto"

# Umbrales de la escala final
ESCALA = [
    (78, "Muy bueno", "Andá seguro"),
    (64, "Bueno", "Vale la pena"),
    (50, "Regular", "Probá un rato"),
    (36, "Flojo", "Cuesta"),
    (0, "Malo", "Mejor quedarse"),
]