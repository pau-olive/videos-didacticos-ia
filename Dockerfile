# Entorno reproducible para renderizar los vídeos: Manim Community + edge-tts.
FROM manimcommunity/manim:stable
USER root
RUN /opt/venv/bin/python -m pip install --no-cache-dir edge-tts \
 && apt-get update && apt-get install -y --no-install-recommends fonts-dejavu-core \
 && rm -rf /var/lib/apt/lists/*
USER manimuser
WORKDIR /manim
ENV PYTHONPATH=/manim
