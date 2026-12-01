"""Plantilla de los vídeos didácticos (Manim + voz edge-tts).

Variables de entorno:
    VOZ=es-ES-AlvaroNeural   voz de edge-tts (cualquier voz de `edge-tts --list-voices`)
    VOZ=off                  sin voz ni red: cada frase dura lo que tardaría en leerse (pruebas rápidas)
    SUBTITULOS=1             dibuja subtítulos con el texto de cada frase

Uso en cada vídeo:
    class Video(Clase):
        def construct(self):
            with self.voz("Texto que se dice"):
                self.play(...)
"""
import asyncio, hashlib, os, textwrap
from contextlib import contextmanager
import av, edge_tts
from manim import *

VOZ = os.environ.get("VOZ", "es-ES-AlvaroNeural")
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voces")
os.makedirs(CACHE, exist_ok=True)
FUENTE = "Segoe UI" if os.name == "nt" else "DejaVu Sans"
EMOJI = "Segoe UI Emoji" if os.name == "nt" else "Noto Color Emoji"
MONO = "Consolas" if os.name == "nt" else "DejaVu Sans Mono"  # fuente del código en pantalla
FONDO = "#0f172a"
AZUL, VERDE, ROJO, AMARILLO, MORADO, NARANJA, GRIS = "#60a5fa", "#4ade80", "#f87171", "#facc15", "#c084fc", "#fb923c", "#94a3b8"
config.background_color = FONDO


def tts(texto: str) -> tuple[str | None, float]:
    if VOZ == "off":
        return None, max(1.2, len(texto.split()) / 2.6)
    h = hashlib.md5((VOZ + texto).encode()).hexdigest()[:16]
    ruta = os.path.join(CACHE, h + ".mp3")
    if not os.path.exists(ruta):
        for i in range(4):
            try:
                asyncio.run(edge_tts.Communicate(texto, VOZ, rate="-4%").save(ruta + ".tmp"))
                os.replace(ruta + ".tmp", ruta)
                break
            except Exception:
                if i == 3:
                    raise
    with av.open(ruta) as c:
        dur = float(c.duration) / 1_000_000 if c.duration else float(c.streams.audio[0].duration * c.streams.audio[0].time_base)
    return ruta, dur


def T(texto, size=36, color=WHITE, **kw):
    return Text(texto, font=FUENTE, font_size=size, color=color, **kw)


DIBUJOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dibujos")
os.makedirs(DIBUJOS, exist_ok=True)


def E(emoji, size=80):
    """Dibujito de colores (Twemoji, CC-BY 4.0) a partir de un emoji."""
    import urllib.request
    cod = "-".join(f"{ord(c):x}" for c in emoji if ord(c) != 0xFE0F)
    ruta = os.path.join(DIBUJOS, cod + ".svg")
    if not os.path.exists(ruta):
        url = f"https://cdn.jsdelivr.net/gh/jdecked/twemoji@latest/assets/svg/{cod}.svg"
        urllib.request.urlretrieve(url, ruta)
    m = SVGMobject(ruta)
    m.height = size / 80 * 0.9
    return m


class Clase(Scene):
    subtitulos = os.environ.get("SUBTITULOS", "0") == "1"  # por defecto, sin subtítulos

    @contextmanager
    def voz(self, texto: str, pausa: float = 0.35):
        ruta, dur = tts(texto)
        if ruta:
            self.add_sound(ruta)
        t0 = self.renderer.time
        sub = None
        if self.subtitulos:
            lineas = textwrap.wrap(texto, 70)
            sub = VGroup(*[T(l, 22, color="#e2e8f0") for l in lineas]).arrange(DOWN, buff=0.08)
            caja = BackgroundRectangle(sub, color=BLACK, fill_opacity=0.55, buff=0.12)
            sub = VGroup(caja, sub).to_edge(DOWN, buff=0.15)
            self.add_foreground_mobject(sub)
        self.dur = dur
        yield dur
        resto = dur + pausa - (self.renderer.time - t0)
        if resto > 0:
            self.wait(resto)
        if sub is not None:
            self.remove_foreground_mobject(sub)
            self.remove(sub)

    def decir(self, texto, pausa=0.35):
        with self.voz(texto, pausa):
            pass

    def limpiar(self, rt=0.6):
        objs = [m for m in self.mobjects if m not in self.foreground_mobjects]
        if objs:
            self.play(*[FadeOut(m) for m in objs], run_time=rt)

    def portada(self, modulo, titulo, emoji):
        e = E(emoji, 140)
        t = T(titulo, 52, weight=BOLD).next_to(e, DOWN, buff=0.4)
        if t.width > 12.5:
            t.scale_to_fit_width(12.5)
        m = T(modulo, 26, color=GRIS).next_to(t, DOWN, buff=0.3)
        self.play(FadeIn(e, scale=0.5), Write(t), run_time=1.5)
        self.play(FadeIn(m, shift=UP * 0.2))
        return VGroup(e, t, m)

    def seccion(self, numero, titulo):
        n = T(str(numero), 90, color=AMARILLO, weight=BOLD)
        t = T(titulo, 46, weight=BOLD).next_to(n, RIGHT, buff=0.5)
        g = VGroup(n, t).move_to(ORIGIN)
        if g.width > 13:
            g.scale_to_fit_width(13)
        self.play(FadeIn(n, shift=RIGHT), Write(t), run_time=1)
        self.wait(0.4)
        self.play(g.animate.scale(0.5).to_corner(UL, buff=0.3), run_time=0.7)
        return g

    def ficha(self, palabra, definicion, emoji="📌", color=AZUL):
        """Tarjeta de vocabulario: palabra técnica + explicación fácil."""
        p = T(palabra, 40, color=color, weight=BOLD)
        d = VGroup(*[T(l, 28) for l in textwrap.wrap(definicion, 42)]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        e = E(emoji, 70)
        cuerpo = VGroup(p, d).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        g = VGroup(e, cuerpo).arrange(RIGHT, buff=0.5)
        caja = RoundedRectangle(corner_radius=0.3, width=g.width + 0.8, height=g.height + 0.7,
                                stroke_color=color, fill_color="#1e293b", fill_opacity=1)
        caja.move_to(g)
        return VGroup(caja, g)

    def lista(self, items, size=32, buff=0.35):
        filas = VGroup()
        for emoji, texto in items:
            filas.add(VGroup(E(emoji, size + 10), T(texto, size)).arrange(RIGHT, buff=0.3))
        return filas.arrange(DOWN, aligned_edge=LEFT, buff=buff)

    def resumen(self, puntos):
        tit = T("Lo que tienes que saber", 44, color=AMARILLO, weight=BOLD).to_edge(UP, buff=0.5)
        self.play(Write(tit))
        filas = VGroup(*[T("✔  " + p, 28) for p in puntos]).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        if filas.height > 5.6:
            filas.scale_to_fit_height(5.6)
        filas.next_to(tit, DOWN, buff=0.5)
        return tit, filas


def red_neuronal(capas=(3, 4, 4, 2), radio=0.22, dx=2.2, dy=0.75, color=AZUL):
    """Dibujo de una red: devuelve (grupo, lista de capas de círculos, líneas)."""
    cols = VGroup()
    for i, n in enumerate(capas):
        col = VGroup(*[Circle(radius=radio, color=color, fill_color=FONDO, fill_opacity=1, stroke_width=3) for _ in range(n)])
        col.arrange(DOWN, buff=dy - 2 * radio).move_to(RIGHT * (i - (len(capas) - 1) / 2) * dx)
        cols.add(col)
    lineas = VGroup()
    for a, b in zip(cols[:-1], cols[1:]):
        for x in a:
            for y in b:
                lineas.add(Line(x.get_center(), y.get_center(), stroke_width=1.2, stroke_opacity=0.5, color=GRIS, buff=radio))
    return VGroup(lineas, cols), cols, lineas
