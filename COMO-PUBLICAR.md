# Cómo publicarlo, paso a paso

Una sola vez. Después la app queda andando sola, en una dirección fija que
podés mandar por WhatsApp y que funciona en cualquier Android, con wifi o con
datos móviles.

**Qué necesitás:** una cuenta de GitHub. Nada más. No hace falta tarjeta, ni
servidor, ni tener la Mac prendida.

---

## Antes de empezar: este proyecto es aparte

`el-point-de-carlos` vive adentro de la carpeta `Pesca/`, pero **es un
proyecto distinto**, con su propio repositorio. El repo de Berisso lo ignora
(está listado en su `.gitignore`), así que no se van a mezclar nunca.

Eso significa que necesita **su propio repositorio en GitHub**. Es lo mismo
que hiciste para Berisso, una vez más.

---

## Paso 1 · Crear el repositorio vacío

1. Entrá a **https://github.com/new**
2. *Repository name*: **el-point-de-carlos**
3. Dejalo **Public** (Pages gratis solo publica desde repos públicos) y **sin**
   README, ni `.gitignore`, ni licencia: el proyecto ya los tiene.
4. **Create repository**

---

## Paso 2 · Conectar esta carpeta con ese repositorio

En **Terminal**:

```sh
cd ~/Documents/Pesca/el-point-de-carlos
./publicar.sh
```

El script inicializa git si hace falta, hace el primer commit, te pide el
`git remote add origin …` con tu usuario y sube todo.

Si te pide usuario y contraseña, la contraseña es un **token** (no la de
GitHub): se genera en <https://github.com/settings/tokens> → *Generate new
token (classic)* → tildá **repo** → copiá el texto y pegalo ahí.

---

## Paso 3 · Activar Pages

1. En el repositorio: **Settings** → **Pages** (menú de la izquierda)
2. En *Source* elegí **Deploy from a branch**
3. *Branch*: **main** · carpeta: **/docs**
4. **Save**

En un minuto aparece arriba el cartel verde con tu dirección:

```
https://TU-USUARIO.github.io/el-point-de-carlos/
```

Esa es la que mandás por WhatsApp.

---

## Paso 4 · Verificar que los datos se actualicen

1. En el repositorio, pestaña **Actions**
2. Tiene que aparecer *Actualizar datos*. Si no corrió todavía, entrá y tocá
   **Run workflow** → **Run workflow**
3. En un minuto el puntito se pone verde y se actualiza `docs/datos.json`

Si el puntito está rojo, entrá al detalle: el error más común es que el
repositorio no tenga permiso de escritura (*Settings → Actions → General →
Workflow permissions → Read and write permissions*).

---

## Paso 5 · Instalarla en el celular

1. Abrí la dirección en **Chrome** (no en otro navegador).
2. Menú **⋮** → **Instalar aplicación**.
3. Aceptá. Queda el ícono en el escritorio.

Abre a pantalla completa, sin barra del navegador, y **funciona sin señal** con
los últimos datos guardados.

En iPhone igual, pero desde **Safari**: Compartir → *Agregar a pantalla de
inicio*.

---

## Lo que tenés que saber

- **Los datos tienen hasta ~30 minutos de antigüedad.** Para viento, caudal y
  luna es indistinto; si querés el dato al instante, usá el servidor local
  (`./iniciar.sh`).
- **El botón "Actualizar" no cambia el clima**: vuelve a leer el mismo archivo
  hasta que la tarea lo regenere.
- **Los pesos del modelo no se pueden guardar** en la versión publicada (no hay
  servidor que los reciba). Se cambian en el código, en `pesca/config.py`.
- **La tarea corre cada 30 minutos** y deja un commit. Si el repo pasa 60 días
  sin actividad, GitHub pausa las tareas programadas; como la tarea commitea
  sola, no se pausa.

---

## Si algo sale mal

| Lo que ves | Qué pasa | Solución |
|---|---|---|
| Pages dice *"Upgrade to GitHub Pro"* | El repo quedó privado | Settings → General → Danger Zone → cambiar a público |
| La página abre pero sin datos | La tarea todavía no corrió | Actions → *Actualizar datos* → **Run workflow** |
| La acción falla con *permission denied* | Faltan permisos de escritura | Settings → Actions → General → Workflow permissions → **Read and write** |
| No aparece **Instalar** | Estás en la dirección `http://` de tu wifi | Usá la de `https://…github.io` |
| Los datos quedaron viejos | GitHub pausa las tareas tras 60 días sin actividad | Actions → *Actualizar datos* → **Run workflow** |
| Se ve el tablero de Berisso | Copiaste el link viejo | El link nuevo termina en `/el-point-de-carlos/` |

---

## Actualizar la app cuando cambie el código

```sh
cd ~/Documents/Pesca/el-point-de-carlos
git add -A
git commit -m "lo que cambié"
git push
```

GitHub Pages republica solo en un minuto, y la tarea regenera los datos. En el
celular, al abrir la app se actualiza sola.

---

## Alternativas al sitio estático

- **Servidor propio en Render** (datos al instante, pero la instancia gratis
  duerme a los 15 minutos): el `render.yaml` ya está en el proyecto. Entrá a
  <https://dashboard.render.com/blueprints> → *New Blueprint Instance* →
  elegí el repo → *Apply*.
- **Túnel, para probar un rato sin publicar**:

  ```sh
  ssh -R 80:localhost:8766 nokey@localhost.run
  ```

  Da una dirección `https://…` temporal que sirve mientras la Mac esté prendida.