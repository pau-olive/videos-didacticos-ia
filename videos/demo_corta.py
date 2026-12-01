"""Escena corta (unos 40 s) para probar la instalación y ver el estilo de los vídeos.

    ./render.sh demo_corta          -> 480p con voz (edge-tts, necesita internet)
    VOZ=off ./render.sh demo_corta  -> sin voz ni red
"""
from base import *


class Video(Clase):
    def construct(self):
        self.portada("Vídeo de repaso  ·  Demo", "Redes neuronales en 40 segundos", "🧠")
        self.decir("En este vídeo vamos a ver qué es una red neuronal, con palabras muy fáciles.")
        self.limpiar()

        f = self.ficha("Neurona artificial",
                       "Una calculadora pequeñita que mira unos números, decide cuáles importan más y da una respuesta.",
                       "🧮")
        with self.voz("Primera palabra: neurona artificial. Es una calculadora pequeñita que mira unos números y decide cuáles importan más."):
            self.play(FadeIn(f, shift=UP))
        self.limpiar()

        g, cols, lineas = red_neuronal()
        g.shift(UP * 0.4)
        with self.voz("Si juntamos muchas neuronas en filas, tenemos una red neuronal. La información entra por la izquierda y sale por la derecha."):
            self.play(LaggedStart(*[FadeIn(c) for c in cols], lag_ratio=0.3), Create(lineas), run_time=2.5)
            for col in cols:
                self.play(*[c.animate.set_fill(AMARILLO, opacity=1) for c in col], run_time=0.4)
        self.limpiar()

        tit, filas = self.resumen(["Una neurona es una calculadora pequeña",
                                   "Muchas neuronas en capas forman una red",
                                   "La red aprende ajustando cuánto importa cada número"])
        with self.voz("Resumen: neuronas pequeñas, organizadas en capas, que aprenden ajustando cuánto importa cada número."):
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.3) for x in filas], lag_ratio=0.3))
        self.wait(1)
