#!/usr/bin/env bash
# Renderiza en cola todos los vídeos (videos/v*.py) con Docker y deja un log por vídeo en logs/.
# Se salta los que ya estén hechos. Calidad por defecto: m (720p). Ojo: cada vídeo dura 10-18 min.
#   ./render_todos.sh        -> 720p
#   ./render_todos.sh h      -> 1080p
set -uo pipefail
cd "$(dirname "$0")"
q="${1:-m}"
declare -A carpeta=([l]=480p15 [m]=720p30 [h]=1080p60 [k]=2160p60)
mkdir -p logs
for f in videos/v*.py; do
  n=$(basename "$f" .py)
  if [ -f "media/videos/$n/${carpeta[$q]}/$n.mp4" ]; then echo "ya está: $n"; continue; fi
  echo "renderizando $n ..."
  ./render.sh "$n" "$q" > "logs/$n.log" 2>&1 && echo "  ok" || echo "  FALLO (mira logs/$n.log)"
done
