# Cómo está publicado y cómo actualizarlo

**Ya está en línea:**

## 🎣 https://manuelbertoldi-gif.github.io/El-point-de-Carlos/

Esa es la dirección que mandás por WhatsApp. Abre en cualquier Android o iPhone,
con wifi o datos móviles, y se puede instalar como app.

---

## Cómo quedó armado

| Pieza | Dónde |
|---|---|
| Repositorio | <https://github.com/manuelbertoldi-gif/El-point-de-Carlos> (público) |
| Sitio | GitHub Pages, rama `main`, carpeta `/docs` |
| Datos | `docs/datos.json`, regenerado por la tarea *Actualizar datos* |
| Frecuencia | cada 30 minutos, automático |

No hay servidor ni nada que mantener: GitHub sirve los archivos y la tarea
programada reescribe los datos. La Mac puede estar apagada.

> El repositorio es **público** a propósito: GitHub Pages gratis solo publica
> desde repos públicos. Si lo pasás a privado, el sitio deja de andar.

---

## Instalarla en el celular

1. Abrí la dirección en **Chrome** (en Android).
2. Menú **⋮** → **Instalar aplicación** → aceptar.
3. Queda el ícono en la pantalla de inicio.

Abre a pantalla completa, sin barra del navegador, y **funciona sin señal** con
los últimos datos que bajó.

En **iPhone** es igual pero desde **Safari**: Compartir → *Agregar a pantalla de
inicio*.

---

## Actualizar cuando cambiás algo

Si tocaste código, íconos o textos:

```sh
cd ~/Documents/Pesca/el-point-de-carlos
./publicar.sh
```

El script guarda los cambios en un commit, los sube, y abre el sitio. GitHub
Pages republica solo en un minuto.

Si preferís a mano:

```sh
git add -A && git commit -m "lo que cambié" && git push
```

En el celular, al abrir la app se actualiza sola.

**Los datos no hace falta subirlos**: los regenera la tarea cada 30 minutos.

---

## Lo que tenés que saber

- **Los datos tienen hasta 30 minutos de antigüedad.** Para viento, caudal y luna
  es indistinto. Si querés el dato al instante, usá el servidor local
  (`./iniciar.sh`, en <http://127.0.0.1:8766>).
- **El botón "Actualizar" no cambia el clima**: vuelve a leer el mismo archivo
  hasta que la tarea lo regenere.
- **Los pesos del modelo no se guardan** en la versión publicada (no hay servidor
  que los reciba). Se cambian en el código, en `pesca/config.py`, y se publican
  con `./publicar.sh`.
- **Si el repo pasa 60 días sin actividad**, GitHub pausa las tareas programadas.
  No va a pasar: la propia tarea deja un commit cada 30 minutos.

---

## Si algo sale mal

| Lo que ves | Qué pasa | Solución |
|---|---|---|
| Página en blanco o 404 | Pages se rompió o cambió la rama | Settings → Pages → Branch `main`, carpeta `/docs` |
| Dice *"Upgrade to GitHub Pro"* | El repo se volvió privado | Settings → General → Danger Zone → Make public |
| Abre pero sin datos | La tarea no corrió | Actions → *Actualizar datos* → **Run workflow** |
| La acción falla con *permission denied* | Faltan permisos de escritura | Settings → Actions → General → Workflow permissions → **Read and write** |
| Los datos quedaron viejos | Tarea pausada por inactividad | Actions → *Actualizar datos* → **Run workflow** |
| No aparece **Instalar** | Estás en la dirección `http://` local | Usá la de `https://…github.io` |
| Se ve el tablero de Berisso | Copiaste el link viejo | El link termina en `/El-point-de-Carlos/` |
| `git push` pide usuario y contraseña | Se borró la credencial guardada | En Terminal: `./publicar.sh` y seguí las instrucciones, o volvé a iniciar sesión en GitHub Desktop |

Para ver el estado real del sitio en cualquier momento:

```sh
curl -s -o /dev/null -w "%{http_code}\n" https://manuelbertoldi-gif.github.io/El-point-de-Carlos/
```

`200` es que está andando.

---

## Alternativas

- **Servidor propio en Render** (datos al instante, pero la instancia gratis
  duerme a los 15 minutos): el `render.yaml` ya está en el proyecto. Entrá a
  <https://dashboard.render.com/blueprints> → *New Blueprint Instance* → elegí el
  repo → *Apply*.
- **Túnel, para probar un rato sin publicar**:

  ```sh
  ssh -R 80:localhost:8766 nokey@localhost.run
  ```

  Da una dirección `https://…` temporal que sirve mientras la Mac esté prendida.

---

## Un detalle de seguridad

Para dejar todo subido usé la sesión de **GitHub Desktop** que estaba guardada en
el llavero de la Mac. Si te importa rotarla, cerrá sesión en GitHub Desktop
(*GitHub Desktop → Settings → Account → Sign out*) y volvé a entrar: eso genera
un token nuevo y descarta el anterior.