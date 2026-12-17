#!/bin/sh
# Guarda los cambios y los sube a GitHub.
# GitHub Pages los publica solo: no hay que hacer nada más.
# Uso: ./publicar.sh
set -e
cd "$(dirname "$0")"

SITIO="https://manuelbertoldi-gif.github.io/El-point-de-Carlos/"

echo "El Point de Carlos — publicar cambios"
echo ""

if [ ! -d .git ]; then
  echo "· No hay repositorio git en esta carpeta."
  exit 1
fi

git add -A

if ! git diff --cached --quiet 2>/dev/null; then
  git -c user.name="${GIT_AUTHOR_NAME:-Pesca}" \
      -c user.email="${GIT_AUTHOR_EMAIL:-pesca@local}" \
      commit -qm "El Point de Carlos"
  echo "· Cambios guardados en un commit"
else
  echo "· No había cambios nuevos para guardar"
fi

if ! git remote get-url origin >/dev/null 2>&1; then
  echo ""
  echo "Esta carpeta no está conectada a ningún repositorio de GitHub."
  echo "Agregá el remoto y volvé a correr el script:"
  echo ""
  echo "  git remote add origin https://github.com/manuelbertoldi-gif/El-point-de-Carlos.git"
  exit 1
fi

rama=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo main)

# La tarea automática deja un commit con los datos cada 30 minutos, así que casi
# siempre hay algo nuevo en GitHub. Nos ponemos encima antes de subir.
echo "· Trayendo lo último de GitHub"
git pull --rebase origin "$rama" >/dev/null 2>&1 || true

echo "· Subiendo (rama $rama)"
if ! git push origin "$rama"; then
  echo ""
  echo "No pude subir: falta la credencial de GitHub."
  echo ""
  echo "  Opción fácil: abrí GitHub Desktop, elegí este proyecto y tocá"
  echo "               'Push origin'."
  echo ""
  echo "  Opción terminal: volvé a correr el script y, cuando pida usuario y"
  echo "               contraseña, poné tu usuario y un token de"
  echo "               https://github.com/settings/tokens con permiso 'repo'."
  exit 1
fi

echo ""
echo "Listo. En un minuto se actualiza solo en:"
echo "  $SITIO"
echo ""
echo "Los datos del río y del clima se refrescan solos cada 30 minutos"
echo "(los genera la tarea automática del repositorio, no hace falta subir nada)."

command -v open >/dev/null 2>&1 && open "$SITIO" || true