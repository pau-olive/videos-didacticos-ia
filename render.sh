#!/usr/bin/env bash
# Renderiza un vídeo con Docker (no hace falta instalar Manim en el equipo).
#   ./render.sh v07_redes_neuronales            -> 480p rápido (ql)
#   ./render.sh v07_redes_neuronales m          -> 720p   (h = 1080p)
#   ./render.sh v07_redes_neuronales dry        -> sin dibujar: solo comprueba errores
#   ./render.sh v07_redes_neuronales foto       -> solo el último fotograma (PNG, 480p)
#   VOZ=off ./render.sh v07_redes_neuronales    -> sin voz ni red
# Si existe .env (copia de .env.example) se lee; las variables de entorno mandan sobre él.
set -euo pipefail
cd "$(dirname "$0")"
v="${1:?uso: ./render.sh <vNN_nombre> [l|m|h|dry|foto]}"; q="${2:-l}"
if [ -f .env ]; then
  voz_env="${VOZ-}"; subs_env="${SUBTITULOS-}"
  set -a; . ./.env; set +a
  if [ -n "$voz_env" ]; then VOZ="$voz_env"; fi
  if [ -n "$subs_env" ]; then SUBTITULOS="$subs_env"; fi
fi
img=videos-didacticos-ia
docker image inspect "$img" >/dev/null 2>&1 || docker build -t "$img" .
case "$q" in
  dry)  args=(--dry_run) ;;
  foto) args=(-ql -s -o "$v") ;;
  *)    args=("-q$q" -o "$v.mp4") ;;
esac
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/manim \
  -e VOZ="${VOZ:-es-ES-AlvaroNeural}" -e SUBTITULOS="${SUBTITULOS:-0}" \
  "$img" manim "${args[@]}" --disable_caching --progress_bar none "videos/$v.py" Video
