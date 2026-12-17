# El Point de Carlos

Tablero de pesca del **Río Uruguay**, en la costa entrerriana frente a
Gualeguaychú. Junta clima, viento, lluvia, **caudal del río**, luna y noticias
de la zona, y con eso estima cómo va a estar el pique.

Se usa en la compu o **instalado como app en el celular**, y se puede publicar
para pasárselo a otros por WhatsApp.

No necesita instalar nada: Python 3.9 o superior y listo. Todos los datos se
piden a internet y quedan cacheados en `datos/cache/`, así que si se corta la
conexión el tablero sigue mostrando lo último que sabía.

> **Este proyecto es independiente del de Berisso.** Vive adentro de la
> carpeta `Pesca/` pero es su propia aplicación, con su propio repositorio y su
> propia dirección. El repo de Berisso lo ignora (está en su `.gitignore`).

---

## Arrancar

```sh
./iniciar.sh
```

o, sin abrir el navegador:

```sh
python3 servidor.py
```

Queda en <http://127.0.0.1:8766>. El puerto es 8766 y no 8765 para que puedas
tener los dos tableros —Berisso y este— andando al mismo tiempo.

**Para abrirlo desde el celular en la misma red wifi:**

```sh
python3 servidor.py --host 0.0.0.0
```

y entrar a `http://<IP-de-la-mac>:8766` desde el teléfono. Por acá anda todo,
pero **no se puede instalar ni usar sin señal**: para eso hace falta HTTPS,
como se explica más abajo.

---

## Usarlo como app en el celular

El tablero es una **app web instalable** (PWA): se agrega a la pantalla de
inicio, abre sin la barra del navegador y **funciona sin señal** con los
últimos datos que bajó.

**Android (Chrome):** abrí la dirección y tocá **Instalar** en la barra del
tablero (o el menú ⋮ → «Instalar aplicación»).

**iPhone (Safari):** abrí la dirección y tocá **Compartir** → **«Agregar a
pantalla de inicio»**. Tiene que ser Safari; desde Chrome en iOS no se puede.

> **Ojo con esto:** el navegador solo permite instalar y guardar para uso sin
> conexión si la dirección es **HTTPS**. Por `http://192.168.x.x:8766` en la
> red de tu casa el tablero anda perfecto, pero no se puede instalar ni
> funciona sin señal.

## Compartirlo por WhatsApp

El botón **Compartir** del tablero arma el mensaje solo, con el resumen del
día y el link:

> 🎣 El Point de Carlos
> Ahora: 63/100 (Regular)
> Mejor momento: viernes 18 08:00–12:00 (71/100)
> Río: crecida · 12.400 m³/s · subiendo
> Luna: cuarto creciente, 46%
> https://…

En el celular abre el menú de compartir del sistema (elegís WhatsApp y el
contacto). En la compu abre WhatsApp Web con el texto listo.

Lo que **no** se puede es mandar el tablero como archivo adjunto: WhatsApp no
ejecuta páginas web, y además el tablero necesita internet para actualizarse.
Lo que se comparte es el **link**.

## Publicado

Está en línea y andando:

## 🎣 <https://manuelbertoldi-gif.github.io/El-point-de-Carlos/>

El requisito es el de siempre: **HTTPS**, para que ande en cualquier red sin
depender de tu Mac. Quedó como sitio estático en **GitHub Pages** (rama `main`,
carpeta `/docs`), y una tarea automática de GitHub regenera los datos cada 30
minutos. La Mac puede estar apagada.

Como este proyecto es su propio repositorio, tiene **su propio repo en GitHub**
(<https://github.com/manuelbertoldi-gif/El-point-de-Carlos>), separado del de
Berisso.

Para republicar después de cambiar algo: `./publicar.sh`. El detalle está en
[COMO-PUBLICAR.md](COMO-PUBLICAR.md).

---

## Qué muestra

| Bloque | Qué te dice |
|---|---|
| **Pique ahora** | Puntaje de 0 a 100 con un veredicto ("Malo" a "Muy bueno") y los dos motivos que más empujan para arriba y para abajo. Abajo, el mejor momento de la semana. |
| **Próximos días** | Lo primero que ves después del veredicto: una tarjeta por día con el puntaje, la etiqueta y **su mejor ventana de cuatro horas**. El día de la semana mejor marcado con distintivo. Al día en curso solo le cuentan las horas que faltan. |
| **Viento, lluvia y cielo** | Viento, ráfagas, dirección, lluvia y probabilidad, presión y su tendencia, nubosidad, temperatura del aire y del agua, y el caudal del río. Tabla hora por hora de las próximas 24 h. |
| **Pique hora por hora** | Las 48 h que vienen en barras de color; tocás una hora y ves el desglose de los nueve factores. Abajo, las mejores ventanas de la semana. |
| **Corriente y caudal** | Cuánta agua baja ahora (m³/s), si el río viene de bajante, parejo o de crecida, la tendencia a tres días, el pico previsto y el gráfico de nueve días con la mediana de los últimos 30 como referencia. |
| **Luna** | Fase, porcentaje iluminado, edad, salida y puesta, tránsito, y los períodos solunares mayores y menores (los "horarios" clásicos de actividad). |
| **Últimas notas** | Notas de pesca de Gualeguaychú y la zona, con medio y fecha, que abren la nota original. |

---

## De dónde sale cada dato

### Clima, viento y lluvia
[Open-Meteo](https://open-meteo.com), que sirve los modelos numéricos
**ECMWF IFS** y **GFS** — los mismos que hay detrás de Windguru y Windy. Se
piden los dos y el tablero muestra cuánto coinciden: cuando discrepan mucho,
el pronóstico es flojo y conviene mirar el mapa antes de salir.

### Caudal del río
[GloFAS](https://www.open-meteo.com/en/docs/flood-api), el modelo hidrológico
global del servicio europeo Copernicus, servido por Open-Meteo. Da el caudal
diario en m³/s para 30 días hacia atrás y 14 hacia adelante.

El **nivel** (bajante, normal, crecida) se mide contra la **mediana de los
últimos 30 días**, o sea contra lo que viene haciendo el río, no contra una
tabla fija. La serie diaria se interpola con una curva suave para poder
puntuar hora por hora.

### Luna
Cálculo astronómico propio, sin API: series de Meeus para la posición de la
luna y el sol, y búsqueda numérica de los cruces del horizonte.

Validado contra el **USNO** para el 16/12/2026 en El Point de Carlos:

| Dato | Sistema | Referencia |
|---|---|---|
| Salida de la luna | 12:16 | 12:16 |
| Puesta de la luna | 00:17 | 00:17 |
| Salida del sol | 05:38 | 05:38 |
| Puesta del sol | 19:58 | 19:58 |
| Cuarto creciente | 02:42 (17/12) | 02:42 |
| Iluminación | 44 % | 44 % |

### Notas
RSS de **Google Noticias** (no pide clave). Se hacen seis búsquedas
—`pesca Gualeguaychú`, `dorado Gualeguaychú`, `surubí río Uruguay`, `pesca
río Uruguay`, `pesca Concepción del Uruguay`, `pesca Colón Entre Ríos`— con
ventana de 180 días, se mezclan, se descartan las que no hablan de pesca o son
de otro país, y se ordenan por fecha.

---

## Cómo se calcula el pique

Cada factor devuelve un valor entre **-1 y +1**. El puntaje es:

```
pique = 50 + 50 · Σ (peso_i · valor_i)      →  0 a 100
```

| Factor | Qué premia | Qué castiga |
|---|---|---|
| **Fuerza del viento** | 8–20 km/h | calma total y todo lo que pase de 30 km/h |
| **Dirección** | viento de la costa (O/SO), que deja el agua limpia contra la orilla | viento del sector del río (E/NE/SE), que la ensucia |
| **Presión** | estable o subiendo despacio, 1013–1020 hPa | caída rápida (frente que entra) |
| **Lluvia** | seco o llovizna | lluvia fuerte, que enturbia de más |
| **Luna** | nueva y llena (máxima influencia) | cuartos |
| **Corriente del río** | caudal normal o de crecida, moviéndose | bajante fuerte (agua clara y quieta) y desborde |
| **Temperatura del agua** | dentro del rango de la especie | muy fría o muy caliente |
| **Hora** | amanecer y atardecer (y la noche para los de fondo) | pleno mediodía |
| **Solunar** | período mayor o menor activo | fuera de período |

Hay nueve perfiles de especie que cambian los pesos, el rango de temperatura
ideal y el horario:

| Especie | Agua ideal | Qué la mueve |
|---|---|---|
| **Mixto** | 18–24 °C | lo que haya; sirve cuando no buscás una en particular |
| **Dorado** | 20–28 °C | crecida y agua turbia: le esconden la presa |
| **Surubí** | 20–27 °C | canal y fondo; depende del caudal |
| **Patí** | 18–26 °C | nocturno y de fondo, como el bagre |
| **Bagre amarillo** | 17–25 °C | nocturno; la lluvia leve lo activa |
| **Boga** | 18–25 °C | cardumen al pie de la barranca, con corriente |
| **Sábalo** | 16–24 °C | cardumen, depende de la correntada |
| **Pejerrey** | 12–19 °C | agua clara y fresca; la crecida lo corre |
| **Tararira** | 20–28 °C | aguas quietas y remansos, no el canal |

Patí y bagre tienen además el horario invertido: la noche les suma en vez de
restar.

**Los pesos se editan desde el tablero** (sección "Cómo se calcula el pique"),
se guardan en `datos/pesos.json` y se recalculan al instante. Si la
experiencia de años en el río dice otra cosa, se corrige ahí.

---

## En qué se diferencia del tablero de Berisso

Es el mismo sistema, adaptado al lugar. Tres cosas cambiaron de raíz:

1. **Marea por caudal.** En el Plata la marea manda; en el Uruguay manda la
   crecida. Además no hay estación de mareas en Gualeguaychú: la más cercana
   (Nueva Palmira) está a 90 km, río abajo, así que sus horarios no sirven.
   El bloque de mareas se reemplazó por **corriente y caudal** con datos de
   GloFAS.
2. **Temperatura del agua estimada.** El modelo marino de Open-Meteo no tiene
   dato en un río. Se estima por **inercia térmica**: el agua sigue al aire
   amortiguada, con unos tres días de retraso. En pantalla dice "estimada".
3. **Especies y noticias del litoral.** Dorado, surubí, patí y tararira en
   lugar de corvina y pejerrey de plata; búsquedas de noticias en Gualeguaychú,
   Concepción del Uruguay y Colón.

---

## Límites, dichos de frente

- **El caudal es de un modelo global.** GloFAS acierta la tendencia (si viene
  creciendo o bajando) mejor que el número exacto. Si el río está al límite de
  una crecida, contrastá con la regla del puerto o Prefectura.
- **La temperatura del agua es una estimación**, no una medición. Sirve para
  saber si el agua está en el rango de la especie, no para el decimal.
- **El modelo de pique es heurístico.** Sale de prácticas conocidas de pesca
  en el litoral (agua movida, agua turbia, presión estable, luna), no de un
  estudio estadístico de capturas en el lugar. Es una ayuda para decidir, no
  una promesa.
- **Más allá de 72 h** el pronóstico vale poco; los días 5 a 7 son orientativos.
- **Las notas dependen de lo que indexe Google.** Si un medio local no aparece
  ahí, no va a estar en la lista.

---

## Estructura

```
el-point-de-carlos/
├── iniciar.sh              arranca el servidor y abre el navegador
├── servidor.py             servidor HTTP + API JSON (/api/datos, /api/pesos)
├── pruebas.py              pruebas de sanidad (python3 pruebas.py)
├── pesca/
│   ├── config.py           lugar, fuentes, especies y pesos del modelo
│   ├── util.py             HTTP con reintentos, caché en disco, rumbos
│   ├── astronomia.py       luna, sol, salidas/puestas y períodos solunares
│   ├── rio.py              caudal, niveles y corriente del Río Uruguay
│   ├── clima.py            Open-Meteo multi-modelo + agua estimada
│   ├── notas.py            RSS de noticias con filtro de relevancia
│   ├── pique.py            el modelo de puntaje
│   └── servicio.py         arma el paquete que consume el tablero
├── docs/
│   ├── index.html          estructura del tablero
│   ├── estilos.css         estilos
│   ├── app.js              lógica de la interfaz
│   ├── manifest.webmanifest  datos para instalarlo como app
│   ├── sw.js               service worker (funcionar sin señal)
│   └── iconos/             íconos de la app (PNG)
├── herramientas/
│   ├── iconos.py           genera los íconos (necesita Pillow, una sola vez)
│   ├── construir_datos.py  arma docs/datos.json
│   └── prueba_sw.js        prueba del service worker (node)
├── Dockerfile              imagen para publicarlo
├── render.yaml             despliegue en Render (lo lee el Blueprint)
├── fly.toml                despliegue en Fly.io
├── publicar.sh             guarda los cambios y los sube a GitHub
└── datos/
    ├── cache/              respuestas guardadas (se regeneran solas)
    └── pesos.json          tus pesos del modelo
```

---

## Cambiar cosas

- **Coordenadas o nombre del lugar** → `pesca/config.py`, diccionario `LUGAR`.
  El punto actual es la costa frente a las islas del Uruguay, aguas arriba de
  Gualeguaychú.
- **Especies y pesos** → `ESPECIES` y `PESOS_BASE` en `pesca/config.py`. Para
  sumar una especie alcanza con agregar una entrada con `nombre`, `agua_opt`
  (rango de temperatura del agua), `agua_tol` (cuánto aguanta fuera de rango),
  `pesos` y, si es de hábitos nocturnos, `nocturno: True`.
- **Curva de corriente** → `factor_corriente()` en `pesca/rio.py`: la tabla
  relaciona caudal relativo con aporte al pique.
- **Búsquedas de noticias** → `NOTICIAS["consultas"]`.
- **Cada cuánto refresca** → `TTL` en `pesca/config.py`.
- **Puerto del servidor** → `--puerto`.

## Pruebas

```sh
python3 pruebas.py                # backend, modelo, noticias y archivos de la app
node herramientas/prueba_sw.js    # service worker: precacheo y modo sin conexión
```

Verifica la astronomía contra el USNO, la interpolación del caudal y los
umbrales de nivel, que el puntaje quede entre 0 y 100 y que la suma de aportes
cierre, y el filtro de noticias con casos reales (incluidos los falsos
positivos del "Dorado" de un club de básquet).

---

## Fuentes

- Clima y viento: [Open-Meteo](https://open-meteo.com) (ECMWF IFS, GFS)
- Caudal: [GloFAS / Open-Meteo Flood API](https://open-meteo.com/en/docs/flood-api)
- Noticias: [Google Noticias](https://news.google.com)
- Contraste visual: [Windy](https://www.windy.com/?-33.034,-58.141,10) · [Windguru](https://www.windguru.cz/)
- Referencias astronómicas: USNO