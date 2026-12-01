from base import *
import math
import random


# ---------------- helpers propios ----------------
def n(v, d=4):
    """Número con coma decimal y signo menos tipográfico."""
    return f"{v:.{d}f}".replace(".", ",").replace("-", "−")


def sig(z):
    return 1 / (1 + math.exp(-z))


def ajusta(m, w=12.8):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def caja(m, color=GRIS, buff=0.2):
    r = RoundedRectangle(corner_radius=0.15, width=m.width + 2 * buff, height=m.height + 2 * buff,
                         stroke_color=color, stroke_width=2, fill_color="#1e293b", fill_opacity=1).move_to(m)
    return VGroup(r, m)


def tabla(cab, filas, anchos, size=24, h=0.5):
    """Tabla sencilla: celdas str o (str, color). Devuelve VGroup(cabecera, línea, filas)."""
    total = sum(anchos)
    xs, acc = [], -total / 2
    for w in anchos:
        xs.append(acc + w / 2)
        acc += w

    def fila(vals, y, color=WHITE, peso=NORMAL):
        g = VGroup()
        for v, x, w in zip(vals, xs, anchos):
            c = color
            if isinstance(v, tuple):
                v, c = v
            t = T(v, size, color=c, weight=peso)
            if t.width > w * 0.92:
                t.scale_to_fit_width(w * 0.92)
            t.move_to([x, y, 0])
            g.add(t)
        return g

    cabg = fila(cab, 0, AMARILLO, BOLD)
    linea = Line([-total / 2, -h / 2, 0], [total / 2, -h / 2, 0], color=GRIS, stroke_width=2)
    rows = VGroup(*[fila(f, -(i + 1) * h) for i, f in enumerate(filas)])
    return VGroup(cabg, linea, rows)


def eje_horas(length=9, y=-1.2):
    """Recta de las horas de 0 a 5 con números escritos a mano (sin LaTeX)."""
    nl = NumberLine(x_range=[0, 5, 0.5], length=length, color=GRIS, include_tip=False).shift(UP * y)
    nums = VGroup(*[T(str(k), 22, color=GRIS).next_to(nl.n2p(k), DOWN, buff=0.15) for k in range(6)])
    et = T("horas", 22, color=GRIS).next_to(nl, RIGHT, buff=0.2)
    return VGroup(nl, nums, et), nl


X = [1.5, 2.0, 2.5, 3.5, 4.0]
Y = [0, 0, 0, 1, 1]


def clientes_en_recta(nl, alto=0.55):
    g = VGroup()
    for i, (x, y) in enumerate(zip(X, Y)):
        e = E("🧑", 50).move_to(nl.n2p(x) + UP * alto)
        d = Dot(nl.n2p(x), radius=0.12, color=VERDE if y else ROJO)
        lab = T(f"c{i + 1}", 18, color=GRIS).next_to(e, UP, buff=0.05)
        g.add(VGroup(e, d, lab))
    return g


class Video(Clase):
    def seccion(self, numero, titulo):
        self._sec = (numero, titulo)
        return super().seccion(numero, titulo)

    def rehacer(self):
        """Vuelve a poner el título pequeño de la sección (tras limpiar la pantalla)."""
        numero, titulo = self._sec
        nn = T(str(numero), 90, color=AMARILLO, weight=BOLD)
        t = T(titulo, 46, weight=BOLD).next_to(nn, RIGHT, buff=0.5)
        g = VGroup(nn, t)
        if g.width > 13:
            g.scale_to_fit_width(13)
        g.scale(0.5).to_corner(UL, buff=0.3)
        self.play(FadeIn(g), run_time=0.4)
        return g

    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("MP2 · Sistemes d'aprenentatge automàtic  ·  Vídeo de repaso",
                     "Cómo aprenden las máquinas", "🎓")
        sub = T("Tipos de aprendizaje y regresión logística", 32, color=AZUL).shift(DOWN * 2)
        self.play(FadeIn(sub, shift=UP * 0.2))
        self.decir("Hola Pau. En este vídeo vamos a ver las formas que tiene una máquina de aprender, y luego un algoritmo muy famoso: la regresión logística.")
        self.decir("Y al final resolvemos juntos la actividad seis, la del banco, con papel, boli y calculadora, número a número, como en un examen.")
        self.limpiar()

        mapa = self.lista([
            ("👩‍🏫", "1. Aprendizaje supervisado"),
            ("🧩", "2. No supervisado y otras formas de aprender"),
            ("📉", "3. La función de pérdida: medir el error"),
            ("📈", "4. La regresión logística paso a paso"),
            ("⛰️", "5. Cómo corrige: descenso de gradiente"),
            ("🏦", "6. Actividad 6, parte A: a mano"),
            ("📦", "7. Actividad 6, partes B y C"),
            ("🧠", "8. Sorpresa: es una neurona"),
        ], size=28, buff=0.25)
        mapa.shift(UP * 0.4)
        with self.voz("Este es el plan. Ocho pasos, de lo más fácil a lo más difícil."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.15), run_time=3)
        self.limpiar()

        # ---------------- 1. SUPERVISADO ----------------
        s = self.seccion(1, "Aprendizaje supervisado")
        prof = E("👩‍🏫", 120).shift(LEFT * 4.5 + UP * 0.6)
        ejer = VGroup(
            VGroup(E("🐱", 60), T("→ gato", 28, color=VERDE)).arrange(RIGHT, buff=0.2),
            VGroup(E("🐶", 60), T("→ perro", 28, color=NARANJA)).arrange(RIGHT, buff=0.2),
            VGroup(E("🐱", 60), T("→ gato", 28, color=VERDE)).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(RIGHT * 0.5 + UP * 0.6)
        with self.voz("La primera forma de aprender es la supervisada. Es como estudiar con un profesor que te da los ejercicios con las soluciones al lado."):
            self.play(FadeIn(prof, scale=0.6))
            self.play(LaggedStart(*[FadeIn(e, shift=LEFT * 0.3) for e in ejer], lag_ratio=0.4), run_time=2)
        flecha = Arrow(LEFT * 1.5, RIGHT * 1.5, color=AMARILLO).shift(DOWN * 1.6)
        xx = T("X  (lo que miras)", 26, color=AZUL).next_to(flecha, LEFT)
        yy = T("Y  (la respuesta)", 26, color=VERDE).next_to(flecha, RIGHT)
        with self.voz("La máquina ve muchos ejemplos de la forma: esto es lo que miras, que llamamos equis, y esta es la respuesta correcta, que llamamos y griega. Y aprende a pasar de una a otra."):
            self.play(FadeIn(xx), GrowArrow(flecha), FadeIn(yy))
        self.limpiar()

        f1 = self.ficha("Etiqueta", "La respuesta correcta de cada ejemplo (la Y). «Esta foto ES un gato».", "🏷️", VERDE).shift(UP * 1.5)
        f2 = self.ficha("Característica (X)", "Cada dato que describe el ejemplo: horas, metros, precio, edad…", "📋", AZUL).shift(DOWN * 1.4)
        with self.voz("Dos palabras clave. Etiqueta: la respuesta correcta de cada ejemplo. Por eso se llama supervisado: alguien ha puesto las etiquetas."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y característica: cada dato que describe el ejemplo. Por ejemplo, los metros de un piso o las horas que un cliente habló con el banco."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # regresión vs clasificación
        izq = VGroup(T("Regresión", 36, color=AZUL, weight=BOLD),
                     VGroup(E("🏠", 70), T("80 m²", 28)).arrange(RIGHT, buff=0.3),
                     T("↓", 36),
                     T("215.000 €", 34, color=AMARILLO)).arrange(DOWN, buff=0.3).shift(LEFT * 3.3 + UP * 0.3)
        der = VGroup(T("Clasificación", 36, color=VERDE, weight=BOLD),
                     VGroup(E("📧", 70), T("correo", 28)).arrange(RIGHT, buff=0.3),
                     T("↓", 36),
                     VGroup(T("spam", 30, color=ROJO), T("/", 30, color=GRIS), T("no spam", 30, color=VERDE)).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.3).shift(RIGHT * 3.3 + UP * 0.3)
        sep = DashedLine(UP * 2.8, DOWN * 2.2, color=GRIS)
        with self.voz("El supervisado tiene dos sabores. Regresión: cuando la respuesta es un número. Por ejemplo, adivinar el precio de un piso a partir de sus metros."):
            self.play(Create(sep), FadeIn(izq[0]), FadeIn(izq[1]))
            self.play(Write(izq[2]), Write(izq[3]))
        with self.voz("Y clasificación: cuando la respuesta es una categoría, una cajita. Por ejemplo, decidir si un correo es spam o no es spam."):
            self.play(FadeIn(der[0]), FadeIn(der[1]))
            self.play(Write(der[2]), FadeIn(der[3], scale=1.3))
        truco = T("Truco: ¿número? → regresión  ·  ¿cajita? → clasificación", 28, color=AMARILLO).shift(DOWN * 2.3)
        with self.voz("El truco para no liarte: si la respuesta es un número, regresión. Si es una cajita, clasificación."):
            self.play(Write(truco))
        self.limpiar()

        # binaria, multiclase, multietiqueta
        self.decir("Y la clasificación, a su vez, tiene tres tipos. Mira.")
        col1 = VGroup(T("Binaria", 32, color=AZUL, weight=BOLD), E("📧", 70),
                      T("2 opciones:", 24, color=GRIS), T("spam ✔  /  no spam", 26)).arrange(DOWN, buff=0.3)
        col2 = VGroup(T("Multiclase", 32, color=MORADO, weight=BOLD), E("✍️", 70),
                      T("muchas, pero UNA:", 24, color=GRIS), VGroup(*[T(str(d), 26) for d in range(10)]).arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.3)
        col3 = VGroup(T("Multietiqueta", 32, color=NARANJA, weight=BOLD), E("🎬", 70),
                      T("varias a la vez:", 24, color=GRIS),
                      VGroup(T("comedia ✔", 24, color=VERDE), T("romántica ✔", 24, color=VERDE), T("terror ✘", 24, color=ROJO)).arrange(DOWN, buff=0.1)).arrange(DOWN, buff=0.3)
        cols = VGroup(col1, col2, col3).arrange(RIGHT, buff=1.0, aligned_edge=UP).shift(UP * 0.4)
        with self.voz("Binaria: solo hay dos opciones, sí o no. Spam o no spam. Contrata o no contrata."):
            self.play(FadeIn(col1, shift=UP))
        siete = SurroundingRectangle(col2[3][7], color=AMARILLO, buff=0.06)
        with self.voz("Multiclase: hay muchas opciones, pero cada ejemplo es solo una. Un número escrito a mano es un siete, y nada más."):
            self.play(FadeIn(col2, shift=UP))
            self.play(Create(siete))
        with self.voz("Y multietiqueta: un mismo ejemplo puede tener varias etiquetas a la vez. Una película puede ser comedia y romántica al mismo tiempo."):
            self.play(FadeIn(col3, shift=UP))
            self.play(Indicate(col3[3][0], color=VERDE), Indicate(col3[3][1], color=VERDE))
        self.limpiar()

        # ---------------- 2. NO SUPERVISADO ----------------
        s = self.seccion(2, "No supervisado y otras formas")
        with self.voz("Ahora imagina que no hay profesor. Te dan un montón de datos sin ninguna etiqueta y te dicen: búscate la vida. Eso es el aprendizaje no supervisado: la máquina busca ella sola el orden escondido."):
            self.play(FadeIn(E("🤷", 120)))
        self.limpiar()
        self.rehacer()
        random.seed(3)
        centros = [(-3.2, 0.9), (0.0, -0.9), (3.2, 0.8)]
        colores = [AZUL, VERDE, NARANJA]
        puntos = VGroup()
        destinos = []
        for k, (cx, cy) in enumerate(centros):
            for _ in range(7):
                d = Dot([random.uniform(-5.5, 5.5), random.uniform(-2, 2.4), 0], radius=0.11, color=GRIS)
                puntos.add(d)
                destinos.append(([cx + random.uniform(-0.8, 0.8), cy + random.uniform(-0.7, 0.7), 0], colores[k]))
        tit = T("Clustering (agrupar)", 32, color=AMARILLO).to_edge(UP, buff=0.9)
        with self.voz("Primera técnica: clustering, que significa agrupar. Le das clientes sin etiquetas, y la máquina hace montones de clientes parecidos."):
            self.play(Write(tit), LaggedStart(*[FadeIn(p) for p in puntos], lag_ratio=0.03), run_time=1.5)
            self.play(*[p.animate.move_to(d).set_color(c) for p, (d, c) in zip(puntos, destinos)], run_time=2.5)
        fk = self.ficha("K-means", "Hacer K montones de cosas parecidas, como ordenar la ropa por colores.", "🧺", NARANJA).scale(0.7).to_edge(DOWN, buff=1.0)
        with self.voz("El algoritmo más famoso para esto se llama K-means. Es como ordenar la ropa sucia por colores: nadie te dice los grupos, tú ves cuáles se parecen."):
            self.play(FadeIn(fk, shift=UP))
        self.limpiar()

        # reducción de dimensionalidad
        tit = T("Reducción de dimensionalidad (PCA)", 32, color=AMARILLO).to_edge(UP, buff=0.9)
        muchas = VGroup(*[Rectangle(width=0.32, height=3, fill_color=[AZUL, MORADO, VERDE, NARANJA][i % 4], fill_opacity=0.7, stroke_width=1) for i in range(20)]).arrange(RIGHT, buff=0.05).shift(UP * 0.2)
        pocas = VGroup(Rectangle(width=0.8, height=3, fill_color=AZUL, fill_opacity=0.9, stroke_width=1),
                       Rectangle(width=0.8, height=3, fill_color=VERDE, fill_opacity=0.9, stroke_width=1)).arrange(RIGHT, buff=0.1).shift(UP * 0.2)
        lab1 = T("20 columnas", 26, color=GRIS).next_to(muchas, DOWN)
        lab2 = T("2 columnas que resumen casi todo", 26, color=VERDE).next_to(pocas, DOWN)
        with self.voz("Segunda: reducción de dimensionalidad. Dimensión aquí significa columna. Si tienes una tabla con veinte columnas, la máquina las resume en dos o tres que guardan casi toda la información."):
            self.play(Write(tit), FadeIn(muchas), FadeIn(lab1))
            self.play(Transform(muchas, pocas), Transform(lab1, lab2), run_time=2)
        with self.voz("Es como hacer un resumen de un libro: menos páginas, pero la historia sigue ahí. El método típico se llama PCA."):
            self.play(Indicate(muchas))
        self.limpiar()

        # anomalías + asociación
        t1 = T("Detección de anomalías", 30, color=AMARILLO).move_to(LEFT * 3.3 + UP * 2.6)
        nube = VGroup(*[Dot([-3.3 + random.gauss(0, 0.45), 0.3 + random.gauss(0, 0.45), 0], radius=0.09, color=AZUL) for _ in range(25)])
        raro = Dot([-1.0, -1.4, 0], radius=0.13, color=ROJO)
        alarma = E("🚨", 50).next_to(raro, RIGHT, buff=0.15)
        with self.voz("Tercera: detección de anomalías. La máquina aprende cómo es lo normal y avisa cuando algo es muy raro. Por ejemplo, una compra con tu tarjeta a las cuatro de la mañana en otro país."):
            self.play(Write(t1), FadeIn(nube))
            self.play(FadeIn(raro, scale=2), FadeIn(alarma))
            self.play(Flash(raro, color=ROJO))
        t2 = T("Reglas de asociación", 30, color=AMARILLO).move_to(RIGHT * 3.3 + UP * 2.6)
        regla = VGroup(E("🛒", 70), E("🍞", 60), T("→", 44), E("🥛", 60)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.3 + UP * 0.4)
        txt = T("quien compra pan,\nsuele comprar leche", 24, color=GRIS).next_to(regla, DOWN, buff=0.3)
        with self.voz("Y cuarta: reglas de asociación. Mirando miles de tiques del súper, descubre cosas como: quien compra pan suele comprar leche. Así los supermercados deciden qué poner al lado de qué."):
            self.play(Write(t2), FadeIn(regla[:2]))
            self.play(Write(regla[2]), FadeIn(regla[3], shift=LEFT))
            self.play(FadeIn(txt))
        self.limpiar()

        # otras técnicas
        self.decir("Y hay otras tres formas de aprender que también salen en clase.")
        f1 = self.ficha("Semi-supervisado", "Solo unos pocos ejemplos tienen etiqueta; el resto, no. Aprovecha los pocos para entender todos.", "🌗", AZUL).scale(0.8).shift(UP * 1.9)
        f2 = self.ficha("Por refuerzo", "Aprende probando: premio si lo hace bien, castigo si lo hace mal. Como enseñar a un perro.", "🐕", VERDE).scale(0.8).shift(DOWN * 0.1)
        with self.voz("Semi-supervisado: tienes poquitas etiquetas porque ponerlas es caro, y muchísimos datos sin etiqueta. Usa las pocas para entender el resto."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Por refuerzo: la máquina prueba cosas y recibe premios o castigos, como cuando enseñas a un perro con galletas. Así aprendió AlphaGo a jugar al go mejor que nadie."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        frase = VGroup(T("El gato se sube al", 36), T("_____", 36, color=AMARILLO)).arrange(RIGHT, buff=0.3).shift(UP * 1.2)
        tej = T("tejado", 36, color=VERDE).move_to(frase[1])
        f3 = self.ficha("Auto-supervisado", "Se pone las etiquetas a sí mismo: tapa una parte del dato y aprende a adivinarla. Así aprenden ChatGPT y compañía.", "🤖", MORADO).scale(0.8).shift(DOWN * 1.3)
        with self.voz("Y auto-supervisado: la máquina se fabrica sus propios ejercicios. Tapa la siguiente palabra de una frase e intenta adivinarla. El gato se sube al… tejado."):
            self.play(Write(frase))
            self.play(Transform(frase[1], tej))
        with self.voz("Así aprenden los modelos de lenguaje como ChatGPT: leyendo frases de internet y adivinando la palabra siguiente, millones de veces."):
            self.play(FadeIn(f3, shift=UP))
        self.limpiar()

        # ---------------- 3. PÉRDIDA ----------------
        s = self.seccion(3, "La función de pérdida: medir el error")
        fp = self.ficha("Función de pérdida (loss)", "Un número que mide cuánto se equivoca el modelo. Como una nota al revés: cuanto más baja, mejor.", "📉", ROJO)
        with self.voz("Para aprender, la máquina necesita saber cuánto se equivoca. Ese número se llama función de pérdida, o loss. Es como una nota al revés: cuanto más baja, mejor."):
            self.play(FadeIn(fp, shift=UP))
        self.decir("Entrenar un modelo es exactamente esto: ir cambiando sus numeritos internos para que la pérdida baje.")
        self.limpiar()
        self.rehacer()
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 6, 1], x_length=6, y_length=4.2, tips=False, axis_config={"color": GRIS}).shift(LEFT * 2.6 + DOWN * 0.2)
        pts = [(1, 1.8), (2, 1.6), (3, 3.6), (4, 3.2), (5, 5.0)]
        recta = ax.plot(lambda x: 0.8 * x + 0.6, x_range=[0, 6], color=AZUL, stroke_width=4)
        dots = VGroup(*[Dot(ax.c2p(a, b), color=AMARILLO, radius=0.1) for a, b in pts])
        errores = VGroup(*[Line(ax.c2p(a, b), ax.c2p(a, 0.8 * a + 0.6), color=ROJO, stroke_width=4) for a, b in pts])
        cuadros = VGroup()
        for a, b in pts:
            p1, p2 = ax.c2p(a, b), ax.c2p(a, 0.8 * a + 0.6)
            lado = abs(p1[1] - p2[1])
            cuadros.add(Square(lado, stroke_width=0, fill_color=ROJO, fill_opacity=0.35).move_to([p1[0] + lado / 2, (p1[1] + p2[1]) / 2, 0]))
        tit = T("MSE (para regresión)", 30, color=AZUL, weight=BOLD).move_to(RIGHT * 3.6 + UP * 2.2)
        with self.voz("Para regresión, la pérdida típica es el MSE, el error cuadrático medio. Mira: los puntos amarillos son los valores reales, y la recta azul es lo que predice el modelo."):
            self.play(Create(ax), FadeIn(dots), Write(tit))
            self.play(Create(recta))
        with self.voz("Las rayitas rojas son los errores: la distancia de cada punto a la recta. Cada error se eleva al cuadrado, que es literalmente dibujar un cuadrado, y se hace la media."):
            self.play(LaggedStart(*[Create(e) for e in errores], lag_ratio=0.2))
            self.play(LaggedStart(*[GrowFromCenter(c) for c in cuadros], lag_ratio=0.2), run_time=2)
        mse = VGroup(T("MSE = media de", 26), T("(real − predicho)²", 26, color=ROJO)).arrange(DOWN, buff=0.15).next_to(tit, DOWN, buff=0.5)
        por = T("El cuadrado castiga mucho\nlos errores grandes", 22, color=GRIS).next_to(mse, DOWN, buff=0.4)
        with self.voz("Al elevar al cuadrado, un error de dos cuenta como cuatro, y uno de tres cuenta como nueve. Así los errores grandes se castigan mucho más."):
            self.play(Write(mse))
            self.play(FadeIn(por))
        self.limpiar()
        lg = VGroup(T("Para clasificación:", 32, color=GRIS),
                    T("Log-loss  (entropía cruzada)", 40, color=MORADO, weight=BOLD),
                    T("= castigo por estar SEGURO y EQUIVOCARSE", 32, color=AMARILLO)).arrange(DOWN, buff=0.4)
        with self.voz("Y para clasificación, la pérdida típica es la log-loss, también llamada entropía cruzada. Ahora la veremos con calma. Quédate con la idea: castiga muchísimo estar muy seguro y equivocarte."):
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in lg], lag_ratio=0.6), run_time=3)
        self.limpiar()

        # ---------------- 4. REGRESIÓN LOGÍSTICA ----------------
        s = self.seccion(4, "La regresión logística paso a paso")
        aviso = VGroup(T("Se llama «regresión»…", 34), T("…pero sirve para CLASIFICAR", 34, color=AMARILLO)).arrange(DOWN, buff=0.4)
        with self.voz("Cuidado con el nombre, que engaña. Se llama regresión logística, pero sirve para clasificar. Normalmente entre dos opciones: sí o no. Es de los algoritmos más usados y más sencillos de entender."):
            self.play(Write(aviso[0]))
            self.play(Write(aviso[1]))
        self.limpiar()
        self.rehacer()
        banco = E("🏦", 100).shift(LEFT * 4.6 + UP * 0.8)
        prob = VGroup(T("Un banco quiere adivinar si un cliente", 28),
                      T("contratará un servicio (1) o no (0)", 28),
                      T("según las horas que habló con atención al cliente.", 28)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(banco, RIGHT, buff=0.5)
        with self.voz("Usaremos el ejemplo de la actividad seis. Un banco quiere adivinar si un cliente va a contratar un servicio, según las horas que ha hablado con atención al cliente. Uno significa que contrata. Cero, que no."):
            self.play(FadeIn(banco, scale=0.6), FadeIn(prob))
        eje, nl = eje_horas(y=-1.4)
        cl = clientes_en_recta(nl)
        ley = VGroup(VGroup(Dot(color=VERDE), T("contrata (1)", 22)).arrange(RIGHT), VGroup(Dot(color=ROJO), T("no contrata (0)", 22)).arrange(RIGHT)).arrange(RIGHT, buff=0.8).next_to(eje, DOWN, buff=0.45)
        with self.voz("Estos son los cinco clientes, colocados según sus horas. Los que hablaron poco no contrataron. Los que hablaron mucho, sí. Queremos una máquina que lo aprenda."):
            self.play(Create(eje))
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in cl], lag_ratio=0.3), FadeIn(ley), run_time=2.5)
        self.limpiar()

        pasos = VGroup(
            VGroup(E("➕", 46), T("1. Parte lineal:  z = b0 + b1·x", 30)).arrange(RIGHT, buff=0.3),
            VGroup(E("〰️", 46), T("2. Sigmoide:  p = σ(z)  (probabilidad)", 30)).arrange(RIGHT, buff=0.3),
            VGroup(E("🚦", 46), T("3. Umbral:  p ≥ 0,5 → 1,  si no → 0", 30)).arrange(RIGHT, buff=0.3),
            VGroup(E("📉", 46), T("4. Pérdida: log-loss", 30)).arrange(RIGHT, buff=0.3),
            VGroup(E("🔧", 46), T("5. Corregir b0 y b1 (descenso de gradiente)", 30)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).shift(DOWN * 0.2)
        with self.voz("La regresión logística son cinco pasos. Uno, una cuenta lineal. Dos, la sigmoide, que la convierte en probabilidad. Tres, el umbral, que decide sí o no. Cuatro, medir el error. Y cinco, corregir."):
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.3) for p in pasos], lag_ratio=0.5), run_time=5)
        self.limpiar()

        # paso 1: parte lineal
        self.rehacer()
        z = T("z = b0 + b1 · x", 60, color=AMARILLO).shift(UP * 1.5)
        with self.voz("Paso uno: la parte lineal. Zeta es igual a be cero más be uno por equis. Equis son las horas del cliente."):
            self.play(Write(z))
        fb0 = self.ficha("b0 (sesgo o intercepto)", "El punto de partida, las ganas de contratar «de base», antes de mirar las horas.", "🏁", NARANJA).scale(0.7).shift(LEFT * 3.4 + DOWN * 1.2)
        fb1 = self.ficha("b1 (peso)", "Cuánto importa cada hora. Si es grande, cada hora empuja mucho hacia «contrata».", "🎚️", AZUL).scale(0.7).shift(RIGHT * 3.4 + DOWN * 1.2)
        with self.voz("Be cero se llama sesgo, o intercepto: es el punto de partida. Be uno es el peso: cuánto empuja cada hora. A los dos juntos se les llama betas, o parámetros."):
            self.play(FadeIn(fb0, shift=UP))
            self.play(FadeIn(fb1, shift=UP))
        with self.voz("Y lo importante: los betas son lo que la máquina aprende. Al principio valen lo que sea, y el entrenamiento los va ajustando."):
            self.play(Indicate(z, color=VERDE))
        self.limpiar()
        ej = VGroup(T("b0 = −1   b1 = 1   x = 1,5 horas", 32, color=GRIS),
                    T("z = −1 + 1 · 1,5 = 0,5", 44, color=AMARILLO)).arrange(DOWN, buff=0.5).shift(UP * 0.8)
        prob_z = T("Pero z puede ser 0,5… o 7… o −20. ¡Eso no es una probabilidad!", 28, color=ROJO).shift(DOWN * 1.3)
        with self.voz("Por ejemplo, con be cero menos uno, be uno igual a uno y un cliente de una hora y media: zeta es menos uno más uno coma cinco, cero coma cinco."):
            self.play(FadeIn(ej[0]))
            self.play(Write(ej[1]))
        with self.voz("Problema: zeta puede salir cualquier número. Cero coma cinco, siete, o menos veinte. Y nosotros queremos una probabilidad, algo entre cero y uno."):
            self.play(FadeIn(prob_z, shift=UP))
        self.limpiar()

        # paso 2: sigmoide animada
        tit = T("2. La sigmoide:  σ(z) = 1 / (1 + e^(−z))", 32, color=AZUL).to_edge(UP, buff=0.5)
        ax = Axes(x_range=[-6, 6, 1], y_range=[0, 1, 0.5], x_length=10, y_length=3.8, tips=False, axis_config={"color": GRIS}).shift(DOWN * 0.5)
        yl = VGroup(T("0", 22, color=GRIS).next_to(ax.c2p(-6, 0), LEFT), T("0,5", 22, color=GRIS).next_to(ax.c2p(-6, 0.5), LEFT), T("1", 22, color=GRIS).next_to(ax.c2p(-6, 1), LEFT))
        xl = VGroup(*[T(str(k).replace("-", "−"), 20, color=GRIS).next_to(ax.c2p(k, 0), DOWN, buff=0.12) for k in range(-6, 7, 2)])
        zl = T("z", 24, color=GRIS).next_to(ax.c2p(6, 0), RIGHT)
        curva = ax.plot(lambda x: sig(x), color=AZUL, stroke_width=5)
        with self.voz("Paso dos: la función sigmoide. Esta es su fórmula, pero no te asustes: lo que hace es muy fácil. Coge cualquier número y lo aplasta entre cero y uno."):
            self.play(Write(tit))
            self.play(Create(ax), FadeIn(yl), FadeIn(xl), FadeIn(zl))
            self.play(Create(curva), run_time=2)
        fe = self.ficha("e", "Un número fijo, como π. Vale 2,718… En la calculadora es la tecla eˣ.", "🧮", MORADO).scale(0.6).to_corner(UR, buff=0.3).shift(DOWN * 0.9)
        with self.voz("La e es un número fijo, como pi: vale dos coma siete uno ocho. En la calculadora tienes una tecla, e elevado a equis. No hace falta más."):
            self.play(FadeIn(fe))
        self.play(FadeOut(fe))
        zt = ValueTracker(0)
        punto = always_redraw(lambda: Dot(ax.c2p(zt.get_value(), sig(zt.get_value())), radius=0.13, color=AMARILLO))
        guia = always_redraw(lambda: DashedLine(ax.c2p(zt.get_value(), 0), ax.c2p(zt.get_value(), sig(zt.get_value())), color=AMARILLO, stroke_width=2))
        lect = always_redraw(lambda: T(f"z = {n(zt.get_value(), 1)}   →   p = {n(sig(zt.get_value()), 2)}", 30, color=AMARILLO).move_to(UP * 2.4))
        with self.voz("Mira el punto amarillo. Con zeta igual a cero, la sigmoide da justo cero coma cinco: cincuenta por ciento, ni sí ni no."):
            self.play(FadeIn(punto), FadeIn(guia), FadeIn(lect))
        with self.voz("Si zeta es grande y positivo, la probabilidad se acerca a uno. Casi seguro que sí."):
            self.play(zt.animate.set_value(5.5), run_time=3)
        with self.voz("Y si zeta es muy negativo, se acerca a cero. Casi seguro que no. Pero nunca llega a salirse de cero y uno."):
            self.play(zt.animate.set_value(-5.5), run_time=4)
        with self.voz("Nuestro cliente tenía zeta cero coma cinco. La sigmoide da cero coma seis, dos, dos, cinco. O sea, un sesenta y dos por ciento de que contrate."):
            self.play(zt.animate.set_value(0.5), run_time=2.5)
        self.limpiar()

        # paso 3: umbral y frontera
        self.rehacer()
        eje, nl = eje_horas(length=9, y=-1.6)
        axh = Axes(x_range=[0, 5, 1], y_range=[0, 1, 0.5], x_length=9, y_length=3.2, tips=False, axis_config={"color": GRIS})
        axh.shift(nl.n2p(0) - axh.c2p(0, 0))
        cl = VGroup(*[VGroup(Dot(axh.c2p(x, y), radius=0.13, color=VERDE if y else ROJO)) for x, y in zip(X, Y)])
        cur = axh.plot(lambda x: sig(-1 + x), x_range=[0, 5], color=AZUL, stroke_width=5)
        umb = DashedLine(axh.c2p(0, 0.5), axh.c2p(5, 0.5), color=AMARILLO)
        umb_t = T("umbral 0,5", 22, color=AMARILLO).next_to(umb, RIGHT, buff=0.1)
        lab_p = VGroup(T("p", 24, color=GRIS).next_to(axh.c2p(0, 1), LEFT), T("0,5", 20, color=GRIS).next_to(axh.c2p(0, 0.5), LEFT))
        with self.voz("Paso tres: el umbral, en inglés threshold. Aquí tienes la curva de probabilidad para nuestro banco, según las horas. Los puntos rojos abajo no contrataron; los verdes arriba, sí."):
            self.play(Create(eje), FadeIn(lab_p))
            self.play(FadeIn(cl), Create(cur), run_time=2)
        with self.voz("La regla es: si la probabilidad es cero coma cinco o más, el modelo dice uno, contrata. Si es menos, dice cero."):
            self.play(Create(umb), FadeIn(umb_t))
        fr = DashedLine(axh.c2p(1, 0), axh.c2p(1, 1), color=MORADO, stroke_width=4)
        zona0 = Rectangle(width=axh.c2p(1, 0)[0] - axh.c2p(0, 0)[0], height=3.2, fill_color=ROJO, fill_opacity=0.12, stroke_width=0).move_to((axh.c2p(0, 0.5) + axh.c2p(1, 0.5)) / 2)
        zona1 = Rectangle(width=axh.c2p(5, 0)[0] - axh.c2p(1, 0)[0], height=3.2, fill_color=VERDE, fill_opacity=0.12, stroke_width=0).move_to((axh.c2p(1, 0.5) + axh.c2p(5, 0.5)) / 2)
        fr_t = T("frontera: x = −b0 / b1 = 1", 24, color=MORADO).next_to(axh.c2p(1, 1), UP, buff=0.1).shift(RIGHT * 1.3)
        with self.voz("El sitio exacto donde la curva cruza el cero coma cinco se llama frontera de decisión. A la izquierda dice no, a la derecha dice sí. Ahí zeta vale cero, así que equis es menos be cero entre be uno. Con estos betas, una hora."):
            self.play(Create(fr), FadeIn(zona0), FadeIn(zona1))
            self.play(Write(fr_t))
        with self.voz("Fíjate que con estos betas iniciales la frontera está en una hora: dice que todos contratan, y se equivoca con los tres rojos. Hay que entrenar para moverla."):
            self.play(*[Indicate(cl[i][0], color=ROJO, scale_factor=1.8) for i in range(3)])
        self.limpiar()

        # paso 4: log-loss
        tit = T("4. Log-loss: el castigo", 34, color=MORADO, weight=BOLD).to_edge(UP, buff=0.5)
        f1 = T("si era 1:   pérdida = −ln(p)", 30).shift(UP * 1.9 + LEFT * 0.1)
        f2 = T("si era 0:   pérdida = −ln(1 − p)", 30).next_to(f1, DOWN, buff=0.25, aligned_edge=LEFT)
        with self.voz("Paso cuatro: la log-loss. Parece difícil, pero en la práctica solo hay dos casos. Si la respuesta real era uno, la pérdida es menos logaritmo de pe. Si era cero, menos logaritmo de uno menos pe."):
            self.play(Write(tit))
            self.play(Write(f1))
            self.play(Write(f2))
        fln = self.ficha("ln (logaritmo neperiano)", "Una tecla de la calculadora. Con números entre 0 y 1 da negativo; por eso se le pone un menos delante.", "🧮", MORADO).scale(0.65).shift(DOWN * 1.0)
        with self.voz("Ele ene es el logaritmo neperiano, otra tecla de la calculadora. Con números entre cero y uno da negativo, y por eso lleva un menos delante: para que la pérdida salga positiva."):
            self.play(FadeIn(fln))
        self.play(FadeOut(fln), FadeOut(f2))
        ax = Axes(x_range=[0, 1, 0.5], y_range=[0, 4.6, 1], x_length=6, y_length=3.4, tips=False, axis_config={"color": GRIS}).shift(DOWN * 0.8 + LEFT * 2.5)
        xl = VGroup(T("0", 20, color=GRIS).next_to(ax.c2p(0, 0), DOWN), T("0,5", 20, color=GRIS).next_to(ax.c2p(0.5, 0), DOWN), T("1", 20, color=GRIS).next_to(ax.c2p(1, 0), DOWN),
                    T("p que dio el modelo", 20, color=GRIS).next_to(ax, DOWN, buff=0.45), T("castigo", 20, color=GRIS).next_to(ax, LEFT, buff=0.1))
        cur = ax.plot(lambda p: -math.log(p), x_range=[0.01, 1], color=MORADO, stroke_width=5)
        with self.voz("Mira la curva del caso en que la respuesta era sí, uno. Si el modelo dijo pe casi uno, el castigo es casi cero. Si dijo pe casi cero, el castigo se dispara."):
            self.play(Create(ax), FadeIn(xl))
            self.play(Create(cur), run_time=2)
        ej = VGroup(
            VGroup(E("😎", 44), T("dijo 90 % → castigo 0,11", 24, color=VERDE)).arrange(RIGHT, buff=0.2),
            VGroup(E("🤔", 44), T("dijo 50 % → castigo 0,69", 24, color=AMARILLO)).arrange(RIGHT, buff=0.2),
            VGroup(E("🤡", 44), T("dijo 10 % → castigo 2,30", 24, color=ROJO)).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).shift(RIGHT * 3.6 + DOWN * 0.6)
        marcas = [Dot(ax.c2p(p, -math.log(p)), color=c, radius=0.12) for p, c in [(0.9, VERDE), (0.5, AMARILLO), (0.1, ROJO)]]
        with self.voz("Es como el hombre del tiempo. Si dijo noventa por ciento de lluvia y llovió, perfecto, castigo pequeño. Si dijo cincuenta, castigo medio."):
            self.play(FadeIn(marcas[0], scale=2), FadeIn(ej[0]))
            self.play(FadeIn(marcas[1], scale=2), FadeIn(ej[1]))
        with self.voz("Pero si dijo que era imposible, diez por ciento, y llovió, el castigo es enorme. La log-loss castiga estar seguro y equivocarse."):
            self.play(FadeIn(marcas[2], scale=2), FadeIn(ej[2]))
            self.play(Flash(marcas[2], color=ROJO))
        self.limpiar()
        tot = T("Con muchos datos: log-loss = media de los castigos", 30, color=AMARILLO).shift(UP * 0.5)
        tot2 = T("−(1/N) · Σ [ y·ln(p) + (1−y)·ln(1−p) ]", 30, color=GRIS).next_to(tot, DOWN, buff=0.5)
        with self.voz("Y con muchos clientes, simplemente se hace la media de todos los castigos. Esa es la fórmula larga de las diapositivas. La y multiplica para elegir solo uno de los dos casos."):
            self.play(Write(tot))
            self.play(FadeIn(tot2))
        self.limpiar()

        # ---------------- 5. DESCENSO DE GRADIENTE ----------------
        s = self.seccion(5, "Cómo corrige: descenso de gradiente")
        ax = Axes(x_range=[-3, 3, 1], y_range=[0, 9, 3], x_length=8, y_length=3.8, tips=False, axis_config={"color": GRIS}).shift(DOWN * 0.5)
        curva = ax.plot(lambda x: x ** 2, color=AZUL, stroke_width=5)
        xl = T("valor de b1", 22, color=GRIS).next_to(ax, DOWN, buff=0.1)
        yl = T("pérdida", 22, color=GRIS).next_to(ax, LEFT, buff=0.1)
        bola = Dot(ax.c2p(-2.6, 2.6 ** 2), radius=0.16, color=AMARILLO)
        with self.voz("Paso cinco: corregir. Imagina que la pérdida es una montaña y estás arriba con niebla. Quieres bajar al valle, donde el error es mínimo. Tanteas con el pie hacia dónde baja y das un paso."):
            self.play(Create(ax), Create(curva), FadeIn(xl), FadeIn(yl), FadeIn(bola))
            for x in [-1.9, -1.3, -0.85, -0.5, -0.25, -0.1]:
                self.play(bola.animate.move_to(ax.c2p(x, x * x)), run_time=0.5)
        fg = self.ficha("Gradiente", "La pendiente: hacia dónde y cuánto sube el error. Tú vas al revés, cuesta abajo.", "⛰️", AZUL).scale(0.65).to_corner(UR, buff=0.3).shift(DOWN * 0.6)
        with self.voz("Esa pendiente que notas con el pie se llama gradiente. Te dice hacia dónde sube el error, y tú das el paso al revés. Por eso se llama descenso de gradiente."):
            self.play(FadeIn(fg))
        self.limpiar()
        self.rehacer()
        r1 = VGroup(T("b0  ←  b0 − α ·", 44, color=AMARILLO), T("(p − y)", 44, color=AMARILLO)).arrange(RIGHT, buff=0.2).shift(UP * 1.6)
        r2 = T("b1  ←  b1 − α · (p − y) · x", 44, color=AMARILLO).shift(UP * 0.5)
        with self.voz("En la regresión logística, la bajada de la montaña es facilísima. Estas son las dos fórmulas de corrección que te da el profesor. Las vas a usar en el examen."):
            self.play(Write(r1))
            self.play(Write(r2))
        e1 = SurroundingRectangle(r1[1], color=ROJO, buff=0.08)
        expl = VGroup(T("(p − y) = el error: lo que dijo menos lo que era", 26, color=ROJO),
                      T("α (alfa) = learning rate: el tamaño del paso", 26, color=VERDE),
                      T("· x = cuanto más grande era x, más culpa tiene b1", 26, color=AZUL)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(DOWN * 1.3)
        with self.voz("Pe menos y griega es el error: lo que dijo el modelo menos lo que era de verdad. Si dijo sesenta y dos por ciento y era cero, el error es cero coma seis, dos, dos, cinco."):
            self.play(Create(e1), FadeIn(expl[0]))
        with self.voz("Alfa es la tasa de aprendizaje, el learning rate: el tamaño del paso. Y en be uno se multiplica también por equis, porque las horas fueron las que empujaron la cuenta."):
            self.play(FadeIn(expl[1]))
            self.play(FadeIn(expl[2]))
        with self.voz("La idea: si el modelo se pasó, error positivo, los betas bajan. Si se quedó corto, error negativo, los betas suben. Fácil."):
            self.play(Indicate(r1), Indicate(r2))
        self.limpiar()

        # learning rate
        axa = Axes(x_range=[-3, 3, 1], y_range=[0, 9, 3], x_length=5.5, y_length=3.3, tips=False, axis_config={"color": GRIS}).shift(LEFT * 3.4 + DOWN * 0.4)
        axb = axa.copy().shift(RIGHT * 6.8)
        ca, cb = axa.plot(lambda x: x * x, color=AZUL), axb.plot(lambda x: x * x, color=AZUL)
        ta = T("α grande", 28, color=ROJO).next_to(axa, UP)
        tb = T("α pequeño", 28, color=VERDE).next_to(axb, UP)
        da, db = Dot(axa.c2p(-2.5, 6.25), color=AMARILLO, radius=0.13), Dot(axb.c2p(-2.5, 6.25), color=AMARILLO, radius=0.13)
        self.play(Create(axa), Create(axb), Create(ca), Create(cb), Write(ta), Write(tb), FadeIn(da), FadeIn(db))
        with self.voz("Con alfa grande aprendes rápido, pero te pasas de largo y vas saltando de un lado a otro: oscilas. Con alfa pequeño vas seguro, pero lento. Esto lo vamos a ver con números reales en la actividad."):
            for x in [2.3, -2.2, 2.25, -2.2]:
                self.play(da.animate.move_to(axa.c2p(x, x * x)), run_time=0.45)
            for x in [-2.2, -1.9, -1.6, -1.35, -1.1, -0.9]:
                self.play(db.animate.move_to(axb.c2p(x, x * x)), run_time=0.4)
        self.limpiar()

        # estocástico / batch / mini-batch
        self.rehacer()
        self.decir("Última idea antes de la calculadora: cada cuánto corregimos. Hay tres maneras.")
        filas = VGroup()
        nombres = [("Estocástico (SGD)", "corrige tras CADA cliente", AZUL, [1, 1, 1, 1, 1]),
                   ("Batch (lote)", "UNA corrección con la media de todos", VERDE, [5]),
                   ("Mini-batch", "corrige cada grupito", NARANJA, [2, 2, 1])]
        for nombre, desc, col, grupos in nombres:
            gente = VGroup()
            for g in grupos:
                grupo = VGroup(*[E("🧑", 40) for _ in range(g)]).arrange(RIGHT, buff=0.08)
                gente.add(VGroup(grupo, E("🔧", 34).next_to(grupo, RIGHT, buff=0.1)))
            gente.arrange(RIGHT, buff=0.25)
            izq = VGroup(T(nombre, 28, color=col, weight=BOLD), T(desc, 20, color=GRIS)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            filas.add(VGroup(izq, gente))
        for f, yy in zip(filas, [1.5, 0.0, -1.5]):
            f[0].move_to([-6.2, yy, 0], aligned_edge=LEFT)
            f[1].move_to([2.6, yy, 0])
        with self.voz("Estocástico, o SGD: después de cada cliente, corriges los betas. Es como un profesor que te corrige cada ejercicio nada más hacerlo. Rápido, pero da tumbos."):
            self.play(FadeIn(filas[0][0]))
            self.play(LaggedStart(*[FadeIn(g, shift=RIGHT * 0.2) for g in filas[0][1]], lag_ratio=0.4), run_time=2.5)
        with self.voz("Batch: haces los cinco clientes, calculas la media de los errores, y corriges una sola vez. Como corregir el examen entero al final. Más lento pero más estable."):
            self.play(FadeIn(filas[1][0]), FadeIn(filas[1][1], shift=RIGHT * 0.2))
        with self.voz("Y mini-batch: el término medio, por grupitos. Es lo que usan las redes neuronales de verdad."):
            self.play(FadeIn(filas[2][0]), LaggedStart(*[FadeIn(g, shift=RIGHT * 0.2) for g in filas[2][1]], lag_ratio=0.4))
        self.limpiar()

        # ---------------- 6. ACTIVIDAD 6 PARTE A ----------------
        s = self.seccion(6, "Actividad 6, parte A: a mano")
        datos = tabla(["Cliente", "Horas (x)", "¿Contrata? (y)"],
                      [[str(i + 1), n(x, 1), (str(y), VERDE if y else ROJO)] for i, (x, y) in enumerate(zip(X, Y))],
                      [1.8, 2.4, 3.0], size=28, h=0.55).shift(UP * 1.8 + LEFT * 2.5)
        with self.voz("Vamos al examen. Paper, boli i calculadora. Estos son los datos del banco: cinco clientes, sus horas, y si contrataron o no."):
            self.play(FadeIn(datos[0]), Create(datos[1]))
            self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in datos[2]], lag_ratio=0.3), run_time=2.5)
        ini = caja(VGroup(T("Empezamos con:", 26, color=GRIS), T("b0 = −1", 32, color=NARANJA), T("b1 = 1", 32, color=AZUL),
                          T("α = 0,5", 32, color=VERDE), T("umbral = 0,5", 32, color=AMARILLO)).arrange(DOWN, aligned_edge=LEFT, buff=0.18), AMARILLO).move_to(RIGHT * 4 + UP * 0.6)
        with self.voz("El enunciado nos da los valores de partida: be cero menos uno, be uno igual a uno, alfa cero coma cinco y umbral cero coma cinco."):
            self.play(FadeIn(ini, shift=LEFT))
        metodo = T("Una iteración = un cliente: 1 forward · 2 pérdida · 3 backward", 26, color=AMARILLO).shift(DOWN * 2.1)
        with self.voz("Y en la parte A hacemos cinco iteraciones, una por cliente, en orden. En cada una: forward, que es hacia delante, calcular. Luego la pérdida. Y backward, hacia atrás: corregir los betas."):
            self.play(Write(metodo))
        self.limpiar()

        # iteración 1: forward
        self.rehacer()
        cab = VGroup(T("Iteración 1 · cliente 1:", 28, color=AMARILLO, weight=BOLD), T("x = 1,5   y = 0", 28),
                     T("b0 = −1   b1 = 1   α = 0,5", 28, color=GRIS)).arrange(RIGHT, buff=0.5).to_edge(UP, buff=0.95)
        ajusta(cab)
        calc = E("🧮", 60).to_corner(UR, buff=0.3)
        self.play(FadeIn(cab), FadeIn(calc))
        l1 = T("① z = b0 + b1·x = −1 + 1·1,5 = 0,5", 32).shift(UP * 1.6)
        with self.voz("Iteración uno, cliente uno: hora y media, y no contrató. Paso uno, forward. Zeta igual a menos uno más uno por uno coma cinco. Zeta vale cero coma cinco."):
            self.play(Write(l1), run_time=2)
        l2a = T("② e^(−0,5) = 0,6065", 32).next_to(l1, DOWN, buff=0.4, aligned_edge=LEFT)
        l2b = T("    p = 1 / (1 + 0,6065) = 1 / 1,6065 = 0,6225", 32).next_to(l2a, DOWN, buff=0.25, aligned_edge=LEFT)
        with self.voz("Ahora la sigmoide, con la calculadora. Primero e elevado a menos cero coma cinco: cero coma seis cero seis cinco."):
            self.play(Write(l2a), run_time=1.5)
        with self.voz("Le sumamos uno: uno coma seis cero seis cinco. Y uno dividido entre eso da cero coma seis, dos, dos, cinco. Esa es pe, la probabilidad."):
            self.play(Write(l2b), run_time=2)
        l3 = T("③ 0,6225 ≥ 0,5  →  predice 1 (contrata)", 32, color=AMARILLO).next_to(l2b, DOWN, buff=0.4).align_to(l1, LEFT)
        mal = VGroup(E("❌", 44), T("¡Falla! En realidad y = 0", 30, color=ROJO)).arrange(RIGHT, buff=0.2).next_to(l3, DOWN, buff=0.35).align_to(l1, LEFT)
        with self.voz("Cero coma seis dos es mayor que el umbral, así que el modelo predice uno: que contrata. Pero el cliente uno no contrató. El modelo ha fallado."):
            self.play(Write(l3))
            self.play(FadeIn(mal, shift=UP * 0.2))
        self.play(FadeOut(VGroup(l1, l2a, l2b, l3, mal)))

        # iteración 1: pérdida + backward
        p_ = T("p = 0,6225", 28, color=AMARILLO).next_to(cab, DOWN, buff=0.3)
        self.play(FadeIn(p_))
        l4 = VGroup(T("④ pérdida (y = 0):  −ln(1 − 0,6225) = −ln(0,3775) =", 30), T("0,9741", 30, color=ROJO)).arrange(RIGHT, buff=0.15).shift(UP * 1.3)
        ajusta(l4)
        with self.voz("Paso dos, la pérdida. Como la respuesta real era cero, usamos menos logaritmo de uno menos pe. Uno menos cero coma seis dos dos cinco es cero coma tres siete siete cinco."):
            self.play(Write(l4), run_time=2.5)
        with self.voz("Su logaritmo, con la tecla ele ene, es menos cero coma nueve siete cuatro uno. Con el menos delante, la pérdida es cero coma nueve siete cuatro uno. Un castigo bastante grande."):
            self.play(Indicate(l4[1], color=ROJO))
        l5 = T("⑤ error = p − y = 0,6225 − 0 = 0,6225", 30, color=ROJO).next_to(l4, DOWN, buff=0.4).align_to(l4, LEFT)
        with self.voz("Paso tres, backward. Primero el error: pe menos y griega, cero coma seis dos dos cinco menos cero. Cero coma seis dos dos cinco."):
            self.play(Write(l5), run_time=1.5)
        l6 = T("⑥ b0 = −1 − 0,5·0,6225 = −1 − 0,3112 = −1,3112", 30, color=NARANJA).next_to(l5, DOWN, buff=0.35).align_to(l4, LEFT)
        l7 = T("⑦ b1 = 1 − 0,5·0,6225·1,5 = 1 − 0,4668 = 0,5332", 30, color=AZUL).next_to(l6, DOWN, buff=0.35).align_to(l4, LEFT)
        with self.voz("Nuevo be cero: menos uno, menos alfa por el error. Cero coma cinco por cero coma seis dos dos cinco es cero coma tres uno uno dos. Queda menos uno coma tres uno uno dos."):
            self.play(Write(l6), run_time=2)
        with self.voz("Nuevo be uno: uno menos cero coma cinco por el error por las horas, uno coma cinco. Eso es cero coma cuatro seis seis ocho. Queda cero coma cinco tres tres dos."):
            self.play(Write(l7), run_time=2)
        with self.voz("¿Tiene sentido? El modelo dijo demasiado alto, así que los dos betas han bajado. ¡Justo lo que queríamos!"):
            self.play(Indicate(l6), Indicate(l7))
            self.play(Circumscribe(VGroup(l6, l7), color=VERDE))
        self.limpiar()

        # iteraciones 2-5: tabla resumen
        self.rehacer()
        A = [("1", "1,5", "0", "0,5000", "0,6225", "1", "0,9741", "−1,3112", "0,5332"),
             ("2", "2,0", "0", "−0,2449", "0,4391", "0", "0,5782", "−1,5308", "0,0941"),
             ("3", "2,5", "0", "−1,2956", "0,2149", "0", "0,2420", "−1,6382", "−0,1746"),
             ("4", "3,5", "1", "−2,2492", "0,0954", "0", "2,3495", "−1,1859", "1,4085"),
             ("5", "4,0", "1", "4,4479", "0,9884", "1", "0,0116", "−1,1801", "1,4316")]
        aciertoA = [False, True, True, False, True]
        filasA = []
        for r, ok in zip(A, aciertoA):
            f = list(r)
            f[5] = (f[5] + (" ✔" if ok else " ✘"), VERDE if ok else ROJO)
            f[6] = (f[6], ROJO if float(r[6].replace(",", ".")) > 1 else WHITE)
            f[7] = (f[7], NARANJA)
            f[8] = (f[8], AZUL)
            filasA.append(f)
        tA = tabla(["cliente", "x", "y", "z", "p", "predice", "pérdida", "nuevo b0", "nuevo b1"], filasA,
                   [1.1, 0.9, 0.7, 1.5, 1.3, 1.4, 1.4, 1.65, 1.65], size=24, h=0.52).shift(UP * 2.5)
        with self.voz("Las otras cuatro iteraciones son exactamente lo mismo, pero cada vez con los betas nuevos de la anterior. Te las pongo en una tabla. La primera fila es la que acabamos de hacer."):
            self.play(FadeIn(tA[0]), Create(tA[1]), FadeIn(tA[2][0]))
        with self.voz("Cliente dos, con be cero menos uno coma tres uno y be uno cero coma cinco tres. Zeta sale negativo, pe cero coma cuarenta y cuatro: predice cero, y acierta. Aun así hay error, y be uno baja otra vez."):
            self.play(FadeIn(tA[2][1], shift=DOWN * 0.2))
        with self.voz("Cliente tres: otro cero. Acierta, pero be uno sigue bajando, y se vuelve negativo: menos cero coma diecisiete. Tres ceros seguidos le han enseñado que más horas es peor."):
            self.play(FadeIn(tA[2][2], shift=DOWN * 0.2))
            self.play(Indicate(tA[2][2][8], color=ROJO))
        with self.voz("Y llega el cliente cuatro, que sí contrató. El modelo dice nueve por ciento. Estaba seguro y se equivocó: pérdida dos coma tres cinco, el castigo más grande de todos."):
            self.play(FadeIn(tA[2][3], shift=DOWN * 0.2))
            self.play(Indicate(tA[2][3][6], color=ROJO, scale_factor=1.5))
        with self.voz("Como el error es grande y negativo, y las horas son tres coma cinco, be uno pega un salto enorme: de menos cero coma diecisiete a uno coma cuarenta y uno."):
            self.play(Circumscribe(tA[2][3][8], color=AMARILLO))
        with self.voz("Cliente cinco: dice noventa y ocho por ciento, y acierta. Error minúsculo, los betas casi no se mueven. Final: be cero menos uno coma uno ocho cero uno, be uno uno coma cuatro tres uno seis."):
            self.play(FadeIn(tA[2][4], shift=DOWN * 0.2))
            self.play(Circumscribe(VGroup(tA[2][4][7], tA[2][4][8]), color=VERDE))

        # gráfico de b1 oscilando
        axb = Axes(x_range=[0, 5, 1], y_range=[-0.5, 1.5, 0.5], x_length=6, y_length=1.8, tips=False, axis_config={"color": GRIS}).shift(DOWN * 1.55 + LEFT * 2.5)
        b1s = [1, 0.5332, 0.0941, -0.1746, 1.4085, 1.4316]
        cero = DashedLine(axb.c2p(0, 0), axb.c2p(5, 0), color=GRIS, stroke_width=1.5)
        linea_b1 = VMobject(color=AZUL, stroke_width=4).set_points_as_corners([axb.c2p(i, v) for i, v in enumerate(b1s)])
        pts_b1 = VGroup(*[Dot(axb.c2p(i, v), radius=0.07, color=AZUL) for i, v in enumerate(b1s)])
        lb = T("b1 en cada iteración", 22, color=AZUL).next_to(axb, UP, buff=0.05)
        osc = T("Sube y baja:\nα = 0,5 es un paso grande\n→ los betas oscilan", 24, color=AMARILLO).move_to(RIGHT * 3.7 + DOWN * 1.35)
        with self.voz("Si dibujamos be uno en cada iteración, se ve clarísimo: baja, baja, se hace negativo y de golpe sube. Eso es oscilar. Pasa porque alfa cero coma cinco es un paso grande."):
            self.play(Create(axb), Create(cero), FadeIn(lb))
            self.play(Create(linea_b1), FadeIn(pts_b1), run_time=2.5)
            self.play(FadeIn(osc))
        self.limpiar()

        # resultado parte A en la recta
        self.rehacer()
        eje, nl = eje_horas(length=9, y=-0.6)
        cl = clientes_en_recta(nl)
        tt = T("Final A:  b0 = −1,1801   b1 = 1,4316", 32, color=AMARILLO).shift(UP * 2.3)
        fr_t = T("frontera = 1,1801 / 1,4316 = 0,82 horas", 28, color=MORADO).next_to(tt, DOWN, buff=0.3)
        with self.voz("Veamos qué ha aprendido. La frontera es menos be cero entre be uno: uno coma uno ocho entre uno coma cuatro tres. Cero coma ocho dos horas."):
            self.play(Write(tt), Create(eje), FadeIn(cl))
            self.play(Write(fr_t))
        xf = 1.1801 / 1.4316
        fr = DashedLine(nl.n2p(xf) + DOWN * 0.3, nl.n2p(xf) + UP * 1.5, color=MORADO, stroke_width=4)
        zona = Rectangle(width=nl.n2p(5)[0] - nl.n2p(xf)[0], height=1.6, fill_color=VERDE, fill_opacity=0.15, stroke_width=0).next_to(fr, RIGHT, buff=0).align_to(fr, DOWN)
        zl = T("aquí predice «contrata»", 22, color=VERDE).next_to(zona, UP, buff=0.05)
        marcas = VGroup(*[E("✅" if y == 1 else "❌", 34).next_to(c, DOWN, buff=0.7) for c, y in zip(cl, Y)])
        res = T("2 de 5 aciertos", 34, color=ROJO, weight=BOLD).shift(DOWN * 2.1)
        with self.voz("Todos los clientes quedan a la derecha de la frontera, así que dice que todos contratan. Acierta los dos verdes, falla los tres rojos: dos de cinco."):
            self.play(Create(fr), FadeIn(zona), FadeIn(zl))
            self.play(LaggedStart(*[FadeIn(m, scale=1.5) for m in marcas], lag_ratio=0.25), Write(res))
        with self.voz("Moraleja: con una sola vuelta a los datos y un paso tan grande, todavía no ha aprendido bien. Harían falta más vueltas, más épocas."):
            self.play(Indicate(res))
        self.limpiar()

        # ---------------- 7. PARTES B y C ----------------
        s = self.seccion(7, "Actividad 6, partes B y C")
        self.decir("Parte B: los mismos datos y los mismos betas de partida, pero ahora en batch. Calculamos los cinco clientes con los betas iniciales, y corregimos una sola vez con la media.")
        B = [("1", "1,5", "0", "0,5000", "0,6225", "0,6225", "0,9337"),
             ("2", "2,0", "0", "1,0000", "0,7311", "0,7311", "1,4621"),
             ("3", "2,5", "0", "1,5000", "0,8176", "0,8176", "2,0439"),
             ("4", "3,5", "1", "2,5000", "0,9241", "−0,0759", "−0,2655"),
             ("5", "4,0", "1", "3,0000", "0,9526", "−0,0474", "−0,1897")]
        tB = tabla(["cliente", "x", "y", "z = −1 + x", "p", "p − y", "(p − y)·x"],
                   [[a, b, c, d, e, (f, ROJO), (g, MORADO)] for a, b, c, d, e, f, g in B],
                   [1.2, 0.9, 0.7, 1.9, 1.4, 1.7, 2.0], size=24, h=0.5).shift(UP * 2.2)
        with self.voz("Como los betas no cambian entre cliente y cliente, zeta es simplemente menos uno más las horas. Luego la sigmoide de cada uno, el error pe menos y, y el error por equis."):
            self.play(FadeIn(tB[0]), Create(tB[1]))
            self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in tB[2]], lag_ratio=0.35), run_time=3)
        media = tabla([" ", " ", " ", " ", "media →", "0,4096", "0,7969"], [], [1.2, 0.9, 0.7, 1.9, 1.4, 1.7, 2.0], size=26).next_to(tB, DOWN, buff=0.2)
        media[0][5].set_color(ROJO)
        media[0][6].set_color(MORADO)
        with self.voz("Ahora la media de cada columna: sumas los cinco y divides entre cinco. La media del error es cero coma cuatro cero nueve seis. La del error por equis, cero coma siete nueve seis nueve."):
            self.play(FadeIn(media[0]))
            self.play(Circumscribe(media[0][5:], color=AMARILLO))
        u1 = T("b0 = −1 − 0,5·0,4096 = −1,2048", 30, color=NARANJA)
        u2 = T("b1 = 1 − 0,5·0,7969 = 0,6015", 30, color=AZUL)
        us = VGroup(u1, u2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).next_to(media, DOWN, buff=0.35)
        with self.voz("Y una única corrección. Be cero: menos uno menos cero coma cinco por cero coma cuatro cero nueve seis, menos uno coma dos cero cuatro ocho. Be uno: cero coma seis cero uno cinco."):
            self.play(Write(u1))
            self.play(Write(u2))
        self.limpiar()
        self.rehacer()
        ll = VGroup(T("log-loss media:", 30, color=GRIS), T("0,8232", 40, color=ROJO), T("→", 40), T("0,5407", 40, color=VERDE)).arrange(RIGHT, buff=0.3).shift(UP * 2.2)
        with self.voz("¿Ha mejorado? La log-loss media de los cinco clientes era cero coma ocho dos tres dos, y ahora es cero coma cinco cuatro cero siete. Ha bajado: el modelo es mejor."):
            self.play(FadeIn(ll[:2]))
            self.play(Write(ll[2]), FadeIn(ll[3], shift=LEFT))
        eje, nl = eje_horas(length=9, y=-0.6)
        cl = clientes_en_recta(nl)
        xf = 1.2048 / 0.6015
        fr = DashedLine(nl.n2p(xf) + DOWN * 0.3, nl.n2p(xf) + UP * 1.5, color=MORADO, stroke_width=4)
        zona = Rectangle(width=nl.n2p(5)[0] - nl.n2p(xf)[0], height=1.6, fill_color=VERDE, fill_opacity=0.15, stroke_width=0).next_to(fr, RIGHT, buff=0).align_to(fr, DOWN)
        frt = T("frontera = 1,2048 / 0,6015 = 2,00 horas", 26, color=MORADO).shift(UP * 1.4)
        okB = [True, True, False, True, True]
        marcas = VGroup(*[E("✅" if ok else "❌", 34).next_to(c, DOWN, buff=0.7) for c, ok in zip(cl, okB)])
        res = T("4 de 5 aciertos (falla el cliente 3)", 32, color=VERDE, weight=BOLD).shift(DOWN * 2.1)
        with self.voz("La frontera queda en dos horas. Los clientes uno y dos dicen no, bien. El cuatro y el cinco dicen sí, bien. Solo falla el tres, de dos horas y media. Cuatro de cinco."):
            self.play(Create(eje), FadeIn(cl), Write(frt))
            self.play(Create(fr), FadeIn(zona))
            self.play(LaggedStart(*[FadeIn(m, scale=1.5) for m in marcas], lag_ratio=0.25), Write(res))
        with self.voz("Con un solo paso suave, el batch lo ha hecho mejor que los cinco pasos a tumbos de la parte A. Por eso decimos que el batch es más estable."):
            self.play(Indicate(res))
        self.limpiar()

        # parte C
        self.rehacer()
        cC = caja(VGroup(T("Parte C", 32, color=AMARILLO, weight=BOLD), T("b0 = −2   b1 = 0,5   α = 0,25", 30),
                         T("datos en orden INVERSO: 5 → 4 → 3 → 2 → 1", 30, color=NARANJA)).arrange(DOWN, buff=0.2), AMARILLO).shift(UP * 2.2)
        with self.voz("Parte C: otros betas de partida, menos dos y cero coma cinco, un paso más pequeño, alfa cero coma veinticinco, y lo más importante: los clientes en orden inverso, del cinco al uno."):
            self.play(FadeIn(cC, shift=DOWN * 0.3))
        C = [("5", "4,0", "1", "0,5000", "1 ✔", "−1,8750", "1,0000"),
             ("4", "3,5", "1", "0,8355", "1 ✔", "−1,8339", "1,1440"),
             ("3", "2,5", "0", "0,7361", "1 ✘", "−2,0179", "0,6839"),
             ("2", "2,0", "0", "0,3429", "0 ✔", "−2,1036", "0,5124"),
             ("1", "1,5", "0", "0,2083", "0 ✔", "−2,1557", "0,4343")]
        tC = tabla(["cliente", "x", "y", "p", "predice", "nuevo b0", "nuevo b1"],
                   [[a, b, c, d, (e, VERDE if "✔" in e else ROJO), (f, NARANJA), (g, AZUL)] for a, b, c, d, e, f, g in C],
                   [1.2, 0.9, 0.7, 1.4, 1.5, 1.8, 1.8], size=24, h=0.48).next_to(cC, DOWN, buff=0.35)
        with self.voz("Se hace igual que la parte A. Primero llegan los dos que contrataron, y be uno sube hasta uno coma catorce. Pero luego vienen tres ceros seguidos, y lo van bajando."):
            self.play(FadeIn(tC[0]), Create(tC[1]))
            self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in tC[2]], lag_ratio=0.4), run_time=3.5)
            self.play(Circumscribe(VGroup(*[tC[2][i][6] for i in range(5)]), color=AZUL))
        self.limpiar()
        self.rehacer()
        tt = T("Final C:  b0 = −2,1557   b1 = 0,4343   →  frontera 4,96 horas", 28, color=AMARILLO).shift(UP * 2.3)
        ajusta(tt)
        eje, nl = eje_horas(length=9, y=-0.4)
        cl = clientes_en_recta(nl)
        xf = 2.1557 / 0.4343
        fr = DashedLine(nl.n2p(xf) + DOWN * 0.3, nl.n2p(xf) + UP * 1.5, color=MORADO, stroke_width=4)
        marcas = VGroup(*[E("✅" if y == 0 else "❌", 34).next_to(c, DOWN, buff=0.7) for c, y in zip(cl, Y)])
        res = T("predice que NADIE contrata → 3 de 5", 30, color=NARANJA, weight=BOLD).shift(DOWN * 1.9)
        with self.voz("Resultado: la frontera se va hasta casi cinco horas. Predice que nadie contrata. Acierta los tres ceros y falla los dos que sí: tres de cinco."):
            self.play(Write(tt), Create(eje), FadeIn(cl))
            self.play(Create(fr))
            self.play(LaggedStart(*[FadeIn(m, scale=1.5) for m in marcas], lag_ratio=0.25), Write(res))
        lec = VGroup(E("🔀", 50), T("En SGD el ORDEN importa: lo último que ve, le pesa más.\nPor eso se barajan los datos y se dan varias épocas.", 24, color=AMARILLO)).arrange(RIGHT, buff=0.3).shift(DOWN * 2.6 + UP * 0.05)
        self.play(FadeOut(res))
        lec.move_to(DOWN * 1.95)
        with self.voz("¿Qué enseña la parte C? Que en el estocástico el orden de los datos importa. Como terminó con tres ceros seguidos, se quedó sesgado hacia el no. Lo último que ve le pesa más."):
            self.play(FadeIn(lec, shift=UP * 0.2))
        with self.voz("Por eso en la vida real se barajan los datos antes de cada vuelta, y se dan muchas vueltas, muchas épocas, no solo una."):
            self.play(Indicate(lec[0]))
        self.limpiar()

        comp = tabla(["", "Cómo corrige", "Aciertos", "Lección"],
                     [[("A", AMARILLO), "SGD, α = 0,5", ("2 / 5", ROJO), "paso grande → oscila"],
                      [("B", AMARILLO), "batch, 1 paso", ("4 / 5", VERDE), "la media → estable"],
                      [("C", AMARILLO), "SGD, orden inverso", ("3 / 5", NARANJA), "el orden importa"]],
                     [0.8, 3.6, 1.8, 4.6], size=28, h=0.75).shift(UP * 1.0)
        with self.voz("Resumen de la actividad seis. A: estocástico con paso grande, oscila, dos de cinco. B: batch, estable, cuatro de cinco. C: el orden importa, tres de cinco. Y en todos, una sola vuelta se queda corta."):
            self.play(FadeIn(comp[0]), Create(comp[1]))
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in comp[2]], lag_ratio=0.5), run_time=3)
        self.limpiar()

        # ---------------- 8. ES UNA NEURONA ----------------
        s = self.seccion(8, "Sorpresa: es una neurona")
        ent = VGroup(E("⏱️", 60), T("x (horas)", 26)).arrange(DOWN, buff=0.15).shift(LEFT * 5 + UP * 0.3)
        neu = Circle(radius=1.0, color=AMARILLO, fill_color="#1e293b", fill_opacity=1, stroke_width=5).shift(LEFT * 0.6 + UP * 0.3)
        dentro = VGroup(T("z = b0 + b1·x", 22), T("σ(z)", 30, color=AZUL)).arrange(DOWN, buff=0.15).move_to(neu)
        f1 = Arrow(ent.get_right(), neu.get_left(), buff=0.15, color=GRIS)
        w = T("× b1 (peso)", 24, color=AZUL).next_to(f1, UP, buff=0.1)
        bb = T("+ b0 (sesgo)", 24, color=NARANJA).next_to(neu, UP, buff=0.2)
        sal = VGroup(T("p = 0,62", 30, color=AMARILLO), T("→ ¿contrata?", 24, color=GRIS)).arrange(DOWN, buff=0.1).shift(RIGHT * 4.3 + UP * 0.3)
        f2 = Arrow(neu.get_right(), sal.get_left(), buff=0.15, color=VERDE)
        with self.voz("Y ahora, la sorpresa final. Fíjate en lo que hemos hecho: una entrada, las horas, se multiplica por un peso, be uno, y se le suma un sesgo, be cero."):
            self.play(FadeIn(ent), GrowArrow(f1), Write(w))
            self.play(GrowFromCenter(neu), FadeIn(dentro[0]), FadeIn(bb))
        with self.voz("Luego pasa por una función de activación, la sigmoide, y sale una probabilidad. ¡Eso es exactamente una neurona artificial!"):
            self.play(FadeIn(dentro[1]), GrowArrow(f2), FadeIn(sal))
            self.play(neu.animate.set_fill(AMARILLO, opacity=0.3))
        eq = VGroup(T("regresión logística  =  1 neurona", 34, color=AMARILLO, weight=BOLD),
                    T("suma ponderada + sigmoide + log-loss + descenso de gradiente", 24, color=GRIS)).arrange(DOWN, buff=0.2).shift(DOWN * 1.8)
        with self.voz("Una regresión logística es una neurona con activación sigmoide, que aprende con log-loss y descenso de gradiente."):
            self.play(Write(eq))
        self.limpiar()
        g, cols, lin = red_neuronal((3, 5, 5, 1), dx=2.4, dy=0.75)
        g.shift(DOWN * 0.1)
        tt = T("Una red neuronal = muchas de estas, en capas", 32, color=AMARILLO).to_edge(UP, buff=0.9)
        with self.voz("Y una red neuronal no es más que muchas de estas neuronas, colocadas en capas, pasándose los resultados. Lo que has hecho hoy a mano es la pieza básica del deep learning."):
            self.play(Write(tt), FadeIn(g))
            self.play(LaggedStart(*[c.animate(rate_func=there_and_back).set_fill(AMARILLO, opacity=0.8) for c in cols], lag_ratio=0.35), run_time=2.5)
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "Supervisado = con etiquetas. Regresión (número) o clasificación (cajita)",
            "Clasificación: binaria, multiclase o multietiqueta",
            "No supervisado: clustering, reducir columnas, anomalías, asociación",
            "Semi-supervisado, por refuerzo (premios) y auto-supervisado (ChatGPT)",
            "Pérdida = cuánto se equivoca. MSE (regresión) y log-loss (clasificación)",
            "z = b0 + b1·x  →  p = σ(z) = 1/(1+e^(−z))  →  p ≥ 0,5 dice 1",
            "Frontera de decisión: x = −b0 / b1",
            "Log-loss = castigo por estar seguro y equivocarse",
            "Corregir: b0 ← b0 − α(p−y)   ·   b1 ← b1 − α(p−y)·x",
            "SGD (cada dato, el orden importa) · batch (media, estable) · mini-batch",
            "Regresión logística = una neurona con sigmoide",
        ])
        with self.voz("Resumen. Supervisado es aprender con etiquetas: regresión si la respuesta es un número, clasificación si es una cajita, que puede ser binaria, multiclase o multietiqueta."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:2]], lag_ratio=0.4))
        with self.voz("No supervisado es sin etiquetas: agrupar, resumir columnas, buscar cosas raras o reglas como pan y leche. Y además están el semi-supervisado, el refuerzo y el auto-supervisado."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[2:4]], lag_ratio=0.4))
        with self.voz("La pérdida mide el error. La regresión logística calcula zeta, la pasa por la sigmoide, y con el umbral decide. La frontera está donde zeta vale cero."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[4:7]], lag_ratio=0.4))
        with self.voz("La log-loss castiga estar seguro y equivocarse. Los betas se corrigen con alfa por el error. Y se puede corregir uno a uno, en batch o en mini-batch."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[7:10]], lag_ratio=0.4))
        with self.voz("Y lo más bonito: una regresión logística es una neurona."):
            self.play(FadeIn(filas[10], shift=RIGHT * 0.2))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("💪", 120), T("¡Ya puedes hacer la actividad 6 a mano!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Coge papel, boli y calculadora, y repite tú la iteración uno sin mirar. Si te sale cero coma cinco tres tres dos, lo tienes. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
