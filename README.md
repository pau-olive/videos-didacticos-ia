<p align="center"><img src="docs/cover.png" alt="Vídeos didácticos de IA" width="100%"></p>

# Vídeos didácticos de IA

Quince vídeos de repaso de inteligencia artificial y Big Data escritos como código: animaciones con Manim, voz en español generada con TTS y un lenguaje muy básico pensado para quien empieza desde cero.

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-38bdf8)
![Python](https://img.shields.io/badge/python-3.10%2B-3776ab)
![Manim](https://img.shields.io/badge/Manim%20Community-0.22-0f172a)
![Estado](https://img.shields.io/badge/estado-funcional-4ade80)

## Qué hace

- Cada vídeo es un guion en Python (`videos/vNN_*.py`): las frases de la narración y las animaciones van juntas, así que el vídeo se edita como cualquier otro código y se vuelve a renderizar en un comando.
- La voz se genera sola con **edge-tts** (voz neuronal `es-ES-AlvaroNeural`, sin clave de API) y se sincroniza con las animaciones: si una animación dura menos que la frase, el vídeo espera; si dura más, la frase siguiente empieza después.
- Plantilla común (`base.py`) con piezas reutilizables: portada, secciones numeradas, fichas de vocabulario, listas con dibujos, resumen final, dibujo de una red neuronal y subtítulos opcionales.
- Los dibujos son SVG de Twemoji que se descargan y cachean a partir de un emoji normal (`E("\U0001F9E0")` es un cerebro), de modo que el guion se lee casi como un storyboard.
- 15 temas, de 10 a 18 minutos cada uno: Python desde cero, qué es la IA, regresión logística, datos con pandas, KNN, árboles y Random Forest, redes neuronales, PyTorch, CNN y transfer learning, Big Data y pipelines, sesgos y ética, evaluación de modelos (2 partes), mapa de algoritmos de ML y XGBoost.
- Modo sin voz (`VOZ=off`) para probar sin red y modo `dry` que ejecuta el guion sin dibujar para detectar errores en segundos.

## Capturas

Fotogramas y GIF sacados de renders reales a baja calidad (480p) con `./render.sh`.

<p align="center"><img src="docs/demo.gif" alt="GIF de la demo corta" width="80%"></p>

| | |
|---|---|
| ![Neurona artificial](docs/screenshots/01-neurona.png) | ![KNN](docs/screenshots/03-knn.png) |
| ![Matriz de confusión](docs/screenshots/02-metricas.png) | ![Distancia euclídea](docs/screenshots/04-distancia.png) |

## Arquitectura

```mermaid
flowchart LR
    G["videos/vNN_*.py<br/>guion: frases + animaciones"] --> B["base.py<br/>clase Clase(Scene)"]
    B -->|"with self.voz(texto)"| TTS["edge-tts<br/>voz neuronal"]
    TTS --> CV["voces/*.mp3<br/>caché por hash"]
    B -->|"E(emoji)"| TW["Twemoji SVG"]
    TW --> CD["dibujos/*.svg<br/>caché"]
    CV --> M["Manim<br/>render + audio"]
    CD --> M
    B --> M
    M --> MP4["media/videos/.../vNN.mp4"]
```

- **`base.py`**: la plantilla. `Clase` hereda de `Scene` de Manim y añade el gestor de contexto `voz()`, que genera (o reutiliza) el audio de la frase, lo añade a la pista, ejecuta las animaciones del bloque y al salir espera lo que falte para que audio e imagen acaben a la vez.
- **`videos/`**: un fichero por vídeo con una clase `Video`. `demo_corta.py` es una escena de 40 segundos para probar la instalación.
- **`voces/` y `dibujos/`**: cachés. El audio se nombra con un hash de voz + texto, así que solo se regenera la frase que cambia. Los SVG que usan los vídeos ya vienen incluidos para no depender de la CDN.
- **`render.sh`**: render con Docker (imagen oficial de Manim Community + edge-tts). `render_todos.sh` hace la cola completa y `render.ps1` sirve para Windows sin Docker.

## Tecnologías

- Python 3.10+
- Manim Community 0.22 (animación) con Cairo y Pango
- edge-tts (síntesis de voz) y PyAV (duración del audio)
- Twemoji (dibujos SVG, CC-BY 4.0)
- Docker (entorno de render reproducible)
- FFmpeg (lo usa Manim para montar el vídeo)

## Puesta en marcha

### Opción A: Docker (recomendada)

Requisitos: Docker y conexión a internet para la voz (sin red, usa `VOZ=off`).

```bash
git clone https://github.com/pau-olive/videos-didacticos-ia.git
cd videos-didacticos-ia
cp .env.example .env            # opcional: voz y subtítulos
./render.sh demo_corta          # construye la imagen la primera vez y renderiza a 480p
```

El vídeo queda en `media/videos/demo_corta/480p15/demo_corta.mp4`.

### Opción B: pip

Requisitos de sistema de Manim: FFmpeg, Cairo y Pango (en Debian/Ubuntu `sudo apt install ffmpeg libcairo2-dev libpango1.0-dev pkg-config python3-dev fonts-dejavu-core`; en otros sistemas, ver la [guía de instalación de Manim](https://docs.manim.community/en/stable/installation.html)).

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=. manim -ql videos/demo_corta.py Video
```

`PYTHONPATH=.` hace falta porque los guiones importan `base.py` desde la raíz del repositorio. En Windows: `.\render.ps1 demo_corta`.

### Configuración

No hace falta ninguna clave. Variables opcionales (en `.env` o en el entorno):

| Variable | Valor por defecto | Para qué |
|---|---|---|
| `VOZ` | `es-ES-AlvaroNeural` | Cualquier voz de `edge-tts --list-voices`. `off` = sin voz ni red: cada frase dura lo que tardaría en leerse. |
| `SUBTITULOS` | `0` | `1` dibuja la frase como subtítulo en la parte de abajo. |

## Uso

```bash
./render.sh v07_redes_neuronales dry        # ejecuta el guion sin dibujar: detecta errores
./render.sh v07_redes_neuronales            # 480p rápido para revisar
./render.sh v07_redes_neuronales foto       # solo el último fotograma, en PNG
./render.sh v07_redes_neuronales h          # 1080p final
VOZ=off ./render.sh v21_evaluacion_2_metricas
SUBTITULOS=1 ./render.sh v04_knn m          # 720p con subtítulos
./render_todos.sh                           # cola con todos los vídeos (720p), log por vídeo en logs/
```

Un vídeo nuevo es un fichero en `videos/` con este esqueleto:

```python
from base import *

class Video(Clase):
    def construct(self):
        self.portada("Vídeo de repaso", "Mi tema", "\U0001F9E0")   # emoji del dibujo
        f = self.ficha("Palabra técnica", "Explicación con palabras fáciles.", "\U0001F4CC")
        with self.voz("Lo que dice la voz mientras aparece la ficha."):
            self.play(FadeIn(f, shift=UP))
```

Tiempos orientativos con una CPU de escritorio: la demo corta tarda menos de un minuto a 480p; un vídeo completo de 12-15 minutos, varios minutos a 480p y bastante más a 1080p.

## Estructura del repositorio

```
base.py                 plantilla común (Clase, voz, fichas, listas, resumen, red neuronal)
videos/
  demo_corta.py         escena de 40 s para probar la instalación
  v00_...v23_*.py       los 15 vídeos
dibujos/                SVG de Twemoji usados por los vídeos (caché)
voces/                  caché de audio TTS (se genera al renderizar, no se versiona)
render.sh               render con Docker (l/m/h, dry, foto)
render_todos.sh         cola de todos los vídeos
render.ps1              render en Windows con un venv local
Dockerfile              Manim Community + edge-tts + fuentes
requirements.txt        dependencias para la opción pip
.env.example            VOZ y SUBTITULOS
docs/                   portada, GIF y capturas
```

## Decisiones técnicas

- **La voz manda en el tiempo.** En vez de ajustar a mano la duración de cada animación, `voz()` mide el MP3 con PyAV y rellena con `wait()` lo que falte. Así se puede reescribir una frase sin tocar el resto del vídeo y nunca se desincroniza.
- **Caché por hash de voz + texto.** Renderizar 15 vídeos supone unas 1.600 frases. Con la caché, cambiar una frase solo regenera ese audio, y probar en baja calidad no repite llamadas al TTS.
- **Sin LaTeX.** Las fórmulas se escriben con texto y símbolos Unicode. La imagen de Docker queda mucho más ligera y el render no depende de una instalación de TeX.
- **Emojis como dibujos.** `E("\U0001F431")` (un gato) convierte el emoji en el SVG de Twemoji correspondiente: dibujos de colores coherentes entre sí, vectoriales (se animan y escalan sin perder calidad) y escribibles directamente en el guion.
- **Modo `dry` y `VOZ=off`.** Ejecutar el guion sin dibujar ni llamar al TTS detecta errores de Python o de Manim en segundos, antes de gastar minutos de render.

## Estado y siguientes pasos

Funcional. Con la imagen de Docker de este repositorio se han ejecutado en modo `dry` (sin errores) los guiones de `v00` a `v08`, se ha renderizado la demo a 480p con `./render.sh demo_corta` y se han sacado fotogramas reales de `v04`, `v07` y `v21` con `-s`. Los vídeos renderizados no están en el repositorio por tamaño; se generan con los scripts.

Siguientes pasos posibles:

- Publicar los vídeos renderizados (por ejemplo, en una lista de reproducción) y enlazarlos aquí.
- Exportar los subtítulos también como fichero `.srt` además de dibujarlos.
- Algunos guiones hacen referencia a prácticas concretas del curso para el que se escribieron; generalizarlos para un público más amplio.

## Licencia

Código bajo licencia MIT, ver [LICENSE](LICENSE). Los dibujos de `dibujos/` son de [Twemoji](https://github.com/jdecked/twemoji) (CC-BY 4.0, Twitter, Inc. y colaboradores).

## Autor

Pau Olivé - https://pau-olive.github.io - https://github.com/pau-olive
