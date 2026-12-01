from base import *
import random


# ---------------------------------------------------------------- helpers propios
def codigo(lineas, size=24):
    filas = VGroup(*[Text(l if l else " ", font=MONO, font_size=size, color="#e2e8f0") for l in lineas])
    filas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    caja = RoundedRectangle(corner_radius=0.2, width=filas.width + 0.6, height=filas.height + 0.5,
                            fill_color="#020617", fill_opacity=1, stroke_color=GRIS, stroke_width=1.5).move_to(filas)
    return VGroup(caja, filas)


def marca(fila, color=AMARILLO):
    return SurroundingRectangle(fila, color=color, buff=0.08, stroke_width=3)


def C(texto, size=26, color=AMARILLO):
    """Texto en fuente de código."""
    return Text(texto, font=MONO, font_size=size, color=color)


def nodo(texto, color=AZUL, size=22, hoja=False):
    """Caja del árbol: pregunta (nodo) o respuesta final (hoja)."""
    t = VGroup(*[T(l, size, color=WHITE) for l in texto.split("\n")]).arrange(DOWN, buff=0.06)
    caja = RoundedRectangle(corner_radius=0.4 if hoja else 0.12, width=t.width + 0.4, height=t.height + 0.3,
                            stroke_color=color, stroke_width=3,
                            fill_color=color if hoja else "#1e293b", fill_opacity=0.35 if hoja else 1)
    caja.move_to(t)
    return VGroup(caja, t)


def rama(a, b, txt="", color=GRIS):
    fl = Arrow(a.get_bottom(), b.get_top(), buff=0.05, stroke_width=3, color=color, max_tip_length_to_length_ratio=0.15)
    if not txt:
        return VGroup(fl)
    et = T(txt, 20, color=VERDE if txt == "sí" else ROJO).move_to(fl.get_center())
    et.shift((LEFT if b.get_x() < a.get_x() else RIGHT) * 0.3)
    return VGroup(fl, et)


def bola(color, r=0.16):
    return Circle(radius=r, color=color, fill_color=color, fill_opacity=0.9, stroke_width=1)


def caja_bolas(nv, nr, cols=5, r=0.16):
    """Caja con nv bolas verdes (compran) y nr rojas (no compran)."""
    bolas = VGroup(*[bola(VERDE, r) for _ in range(nv)], *[bola(ROJO, r) for _ in range(nr)])
    if len(bolas):
        bolas.arrange_in_grid(cols=cols, buff=0.08)
    marco = RoundedRectangle(corner_radius=0.15, width=max(bolas.width, 1.0) + 0.35, height=max(bolas.height, 0.4) + 0.35,
                             stroke_color=GRIS, stroke_width=2).move_to(bolas)
    return VGroup(marco, bolas)


def tabla(filas, xs, size=22, dy=0.62, cab_color=AMARILLO):
    """Tabla sencilla: filas = lista de tuplas de textos; xs = posición x de cada columna (centro)."""
    g = VGroup()
    for i, f in enumerate(filas):
        fila = VGroup()
        for j, x in enumerate(f):
            col = cab_color if i == 0 else (AZUL if j == 0 else WHITE)
            fila.add(T(x, size, color=col).move_to(RIGHT * xs[j] + DOWN * i * dy))
        g.add(fila)
    return g


def mini_arbol(raiz_txt, color=AMARILLO, size=18):
    r = nodo(raiz_txt, color, size)
    a = nodo("…", GRIS, size)
    b = nodo("…", GRIS, size)
    VGroup(a, b).arrange(RIGHT, buff=0.9).next_to(r, DOWN, buff=0.6)
    return VGroup(r, a, b, rama(r, a), rama(r, b))


# datos inventados de la tienda online: x = PageValues, y = minutos mirando productos
def puntos_tienda():
    random.seed(5)
    pts = []
    while len(pts) < 24:
        x, y = random.uniform(0.4, 9.6), random.uniform(0.4, 9.6)
        if abs(x - 3) < 0.35 or abs(y - 4) < 0.35:
            continue
        pts.append((x, y, x > 3 and y > 4))
    ruido = [(1.4, 7.2, True), (6.6, 6.4, False), (7.6, 2.0, True)]
    return pts + ruido, ruido


def ejes_tienda(ancho=5.4, alto=4.4):
    return Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=ancho, y_length=alto, tips=False,
                axis_config={"color": GRIS, "include_ticks": False})


def zona(ax, x0, x1, y0, y1, color, op=0.22):
    p0, p1 = ax.c2p(x0, y0), ax.c2p(x1, y1)
    return Rectangle(width=p1[0] - p0[0], height=p1[1] - p0[1], fill_color=color, fill_opacity=op,
                     stroke_width=0).move_to((p0 + p1) / 2)


class Video(Clase):
    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("RA2 · Algoritmos de Machine Learning  ·  Diapositivas 19-39", "Árboles de decisión, Random Forest y XGBoost", "🌳")
        self.decir("Hola Pau. En este vídeo vamos a repasar el temario de árboles de decisión, Random Forest y XGBoost: las diapositivas diecinueve a treinta y nueve del PowerPoint de algoritmos, y el notebook guiado del profesor.")
        self.decir("Es justo lo que usaste en la práctica de la tienda online. Así que todos los ejemplos van a ser de esa tienda: ¿una visita acaba en compra o no?")
        self.limpiar()

        mapa = self.lista([
            ("🌳", "1. La idea: un juego de preguntas"),
            ("🦴", "2. Anatomía de un árbol"),
            ("✂️", "3. Cómo divide los datos"),
            ("🎱", "4. Impureza: Gini y entropía"),
            ("🌱", "5. Cómo crece el árbol, paso a paso"),
            ("🎛️", "6. Hiperparámetros, profundidad y poda"),
            ("🏠", "7. Árboles para regresión; ventajas y límites"),
            ("🌲", "8. Random Forest: del árbol al bosque"),
            ("📊", "9. Random Forest en la práctica"),
            ("🚀", "10. Gradient Boosting y XGBoost"),
        ], size=25, buff=0.2)
        mapa.move_to(UP * 0.5)
        with self.voz("Este es el plan. Diez pasos: primero un árbol solo, luego un bosque entero, y al final los árboles que trabajan en cadena."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.12), run_time=3.5)
        self.limpiar()

        # ================= 1. IDEA =================
        self.seccion(1, "La idea: un juego de preguntas")
        pers = VGroup(*[E(e, 70) for e in ["👩", "👨", "👱", "👴", "👧", "🧔"]]).arrange_in_grid(2, 3, buff=0.45).shift(LEFT * 3.5 + DOWN * 0.1)
        with self.voz("¿Te acuerdas del juego ¿Quién es quién? Tienes muchas caras y vas haciendo preguntas de sí o no para descartar."):
            self.play(LaggedStart(*[FadeIn(p, scale=0.6) for p in pers], lag_ratio=0.15), run_time=2)
        p1 = T("¿Es un hombre?  →  sí", 28, color=AMARILLO).shift(RIGHT * 2.6 + UP * 1.2)
        p2 = T("¿Tiene barba?  →  sí", 28, color=AMARILLO).shift(RIGHT * 2.6 + UP * 0.2)
        res = T("¡Es este!", 32, color=VERDE).shift(RIGHT * 2.6 + DOWN * 0.9)
        with self.voz("¿Es un hombre? Sí: fuera las mujeres. ¿Tiene barba? Sí: ya lo tienes. Cada pregunta deja menos candidatos."):
            self.play(Write(p1))
            self.play(*[pers[i].animate.set_opacity(0.15) for i in (0, 4)])
            self.play(Write(p2))
            self.play(*[pers[i].animate.set_opacity(0.15) for i in (1, 2, 3)])
            self.play(Write(res), pers[5].animate.scale(1.3))
        self.decir("Un árbol de decisión es eso mismo: divide los datos poco a poco con preguntas sencillas hasta llegar a una respuesta. Y lo bonito es que las preguntas no las inventas tú: el ordenador las descubre mirando los datos.")
        self.limpiar()

        tienda = E("🛒", 100).shift(LEFT * 4.6 + UP * 1.2)
        info = VGroup(T("Online Shoppers: unas 12.330 visitas a una tienda online", 26),
                      T("De cada visita: PageValues, minutos mirando productos,", 26),
                      T("ExitRates, BounceRates, mes, tipo de visitante, finde...", 26),
                      T("Pregunta: ¿la visita acaba en compra?", 28, color=AMARILLO)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(RIGHT * 1.0 + UP * 1.2)
        with self.voz("Tu práctica: el dataset Online Shoppers. Unas doce mil trescientas visitas a una tienda por internet."):
            self.play(FadeIn(tienda, scale=0.6), FadeIn(info[0]))
        with self.voz("De cada visita sabemos cosas: cuánto valor tenían las páginas que vio, cuántos minutos miró productos, si se fue rápido... Y queremos adivinar si compró."):
            self.play(LaggedStart(*[FadeIn(i, shift=LEFT * 0.3) for i in info[1:]], lag_ratio=0.5), run_time=2.5)
        filas = VGroup()
        cab = ["PageValues", "minutos", "mes", "¿compra?"]
        datos = [["0", "2", "May", "No"], ["38", "25", "Nov", "Sí"], ["0", "0", "Mar", "No"]]
        for i, f in enumerate([cab] + datos):
            fila = VGroup(*[T(x, 24, color=(AMARILLO if i == 0 else (VERDE if x == "Sí" else (ROJO if (x == "No" and j == 3) else WHITE)))).move_to(RIGHT * j * 2.4)
                            for j, x in enumerate(f)])
            fila.shift(DOWN * i * 0.48)
            filas.add(fila)
        filas.move_to(DOWN * 1.3 + RIGHT * 0.3)
        with self.voz("Es como un Excel: cada fila es una visita y cada columna un dato. Solo compra alrededor del quince por ciento de las visitas."):
            self.play(LaggedStart(*[FadeIn(f) for f in filas], lag_ratio=0.3), run_time=2)
        self.limpiar()
        f1 = self.ficha("Variable (feature)", "Cada columna que describe una visita. Son las pistas que usa el modelo.", "🔎", AZUL).shift(UP * 1.5)
        f2 = self.ficha("Umbral", "El número de corte de una pregunta: «¿PageValues mayor que 0?». El 0 es el umbral.", "📏", NARANJA).shift(DOWN * 1.3)
        with self.voz("Dos palabras. Variable, o feature: cada columna, cada pista."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y umbral: el número de corte de una pregunta. Como la marca de la altura mínima en una atracción: ¿mides más de un metro veinte? Cada pregunta del árbol es: ¿esta variable es mayor o menor que este umbral?"):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        cl = VGroup(VGroup(E("🏷️", 70), T("Clasificación", 30, color=VERDE, weight=BOLD), T("la hoja da una clase:", 24), T("«compra» o «no compra»", 24, color=VERDE)).arrange(DOWN, buff=0.18),
                    VGroup(E("🔢", 70), T("Regresión", 30, color=AZUL, weight=BOLD), T("la hoja da un número:", 24), T("«este piso vale 210.000 €»", 24, color=AZUL)).arrange(DOWN, buff=0.18)
                    ).arrange(RIGHT, buff=2.0).shift(UP * 0.4)
        with self.voz("Al final del camino hay una predicción. Si lo que buscamos es una categoría, como compra o no compra, es clasificación. Si es un número, como un precio, es regresión. El árbol sirve para las dos cosas."):
            self.play(FadeIn(cl[0], shift=UP))
            self.play(FadeIn(cl[1], shift=UP))
        self.limpiar()

        # ================= 2. ANATOMÍA =================
        self.seccion(2, "Anatomía de un árbol")
        raiz = nodo("¿PageValues ≤ 0?", AMARILLO).move_to(UP * 2.0 + LEFT * 1.2)
        h_no = nodo("No compra", ROJO, hoja=True).move_to(LEFT * 4.2 + UP * 0.2)
        n2 = nodo("¿Minutos en\nproductos ≤ 8?", AZUL).move_to(RIGHT * 1.6 + UP * 0.2)
        h_no2 = nodo("No compra", ROJO, hoja=True).move_to(LEFT * 0.4 + DOWN * 1.7)
        h_si = nodo("Compra", VERDE, hoja=True).move_to(RIGHT * 3.4 + DOWN * 1.7)
        r1, r2 = rama(raiz, h_no, "sí"), rama(raiz, n2, "no")
        r3, r4 = rama(n2, h_no2, "sí"), rama(n2, h_si, "no")
        with self.voz("Vamos a dibujar un árbol de tu práctica. Arriba, la primera pregunta: ¿PageValues es cero? PageValues indica si la persona pasó por páginas que suelen acabar en compra, como el carrito."):
            self.play(FadeIn(raiz, shift=DOWN * 0.3))
        with self.voz("Si es que sí, no vio nada de eso: casi seguro que no compra. Ese camino termina aquí."):
            self.play(GrowArrow(r1[0]), FadeIn(r1[1]))
            self.play(FadeIn(h_no, scale=0.7))
        with self.voz("Si es que no, hacemos otra pregunta: ¿ha mirado productos ocho minutos o menos? Si sí, no compra. Si estuvo más rato, compra."):
            self.play(GrowArrow(r2[0]), FadeIn(r2[1]), FadeIn(n2, shift=DOWN * 0.3))
            self.play(GrowArrow(r3[0]), FadeIn(r3[1]), FadeIn(h_no2, scale=0.7))
            self.play(GrowArrow(r4[0]), FadeIn(r4[1]), FadeIn(h_si, scale=0.7))
        arbol = VGroup(raiz, h_no, n2, h_no2, h_si, r1, r2, r3, r4)
        etqs = [("Nodo raíz", raiz, RIGHT), ("Nodo de decisión", n2, RIGHT), ("Rama", r3[0], LEFT), ("Nodo hoja", h_si, RIGHT)]
        flechas_e = VGroup()
        for txt, obj, lado in etqs:
            t = T(txt, 26, color=AMARILLO, weight=BOLD)
            t.next_to(obj, lado, buff=0.9)
            fl = Arrow(t.get_edge_center(-lado), obj.get_edge_center(lado), buff=0.1, color=AMARILLO, stroke_width=4)
            flechas_e.add(VGroup(t, fl))
        with self.voz("Ahora, los nombres de las piezas. Y fíjate: el árbol se dibuja al revés, con la raíz arriba. El nodo raíz es la primera pregunta, la que mejor divide todo el dataset."):
            self.play(FadeIn(flechas_e[0][0]), GrowArrow(flechas_e[0][1]), Indicate(raiz))
        with self.voz("Un nodo de decisión es una pregunta intermedia: recibe un grupo de visitas y lo parte en dos ramas."):
            self.play(FadeIn(flechas_e[1][0]), GrowArrow(flechas_e[1][1]), Indicate(n2))
        with self.voz("Una rama es cada flecha: une dos nodos y representa una respuesta, sí o no. Como los caminos que se separan en un cruce."):
            self.play(FadeIn(flechas_e[2][0]), GrowArrow(flechas_e[2][1]), Indicate(r3))
        with self.voz("Y un nodo hoja es el final del camino: ya no hay más preguntas, y dentro está la predicción."):
            self.play(FadeIn(flechas_e[3][0]), GrowArrow(flechas_e[3][1]), Indicate(h_si))
        self.play(FadeOut(flechas_e))
        visita = E("🧑‍💻", 45).next_to(raiz, LEFT, buff=0.3)
        with self.voz("Llega una visita nueva. Pasó por el carrito, así que PageValues no es cero: baja por el no. Miró productos quince minutos: otra vez no. Resultado: el árbol dice compra. Cada visita recorre un único camino de la raíz a una hoja."):
            self.play(FadeIn(visita))
            self.play(visita.animate.next_to(n2, LEFT, buff=0.2), run_time=1.5)
            self.play(visita.animate.next_to(h_si, LEFT, buff=0.2), run_time=1.5)
            self.play(Indicate(h_si, color=VERDE, scale_factor=1.2))
        self.decir("Por eso decimos que un árbol es interpretable: puedes leer el camino y explicarle a cualquiera por qué ha dicho que sí.")
        self.limpiar()

        caja = VGroup(C("PageValues <= 0.5", 24, WHITE), C("gini = 0.262", 24, MORADO), C("samples = 9864", 24, AZUL),
                      C("value = [8338, 1526]", 24, NARANJA), C("class = No compra", 24, VERDE)).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        marco = RoundedRectangle(corner_radius=0.15, width=caja.width + 0.6, height=caja.height + 0.5, fill_color="#f8fafc",
                                 fill_opacity=0.08, stroke_color=WHITE).move_to(caja)
        nodo_sk = VGroup(marco, caja).shift(LEFT * 3.2 + UP * 0.4)
        expl = VGroup(T("la pregunta (si se cumple, a la izquierda)", 22),
                      T("cuánta mezcla hay (lo vemos ahora)", 22),
                      T("cuántas visitas llegan a este nodo", 22),
                      T("cuántas de cada clase: no compran / compran", 22),
                      T("lo que diría si parásemos aquí", 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.33)
        for e, c in zip(expl, caja):
            e.next_to(nodo_sk, RIGHT, buff=0.4).match_y(c)
        with self.voz("Cuando dibujes el árbol en Python con plot tree, como en el notebook del profesor, cada caja trae cinco datos. Vamos a leerlos."):
            self.play(FadeIn(nodo_sk))
        with self.voz("La pregunta. Gini, que mide la mezcla. Samples, cuántas visitas llegan aquí: nueve mil ochocientas sesenta y cuatro, las de entrenamiento."):
            for k in range(3):
                self.play(FadeIn(expl[k], shift=LEFT * 0.2), Indicate(caja[k]), run_time=0.8)
        with self.voz("Value: cuántas de cada clase. Ocho mil trescientas no compran y mil quinientas sí. Y class: la clase que gana, la que diría el árbol si se parase aquí."):
            for k in range(3, 5):
                self.play(FadeIn(expl[k], shift=LEFT * 0.2), Indicate(caja[k]), run_time=0.8)
        self.limpiar()
        iris = VGroup(E("🌸", 80), VGroup(T("En el notebook: dataset Iris (flores)", 26, color=MORADO),
                                         C("petal length <= 2.45  →  setosa", 24, WHITE),
                                         T("Las mismas piezas, con flores en vez de visitas.", 24, color=GRIS)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
                      ).arrange(RIGHT, buff=0.5)
        with self.voz("En el notebook el profesor lo hace con flores, el dataset Iris: ¿el pétalo mide menos de dos coma cuarenta y cinco? Pues es una setosa. Mismo árbol, mismas piezas."):
            self.play(FadeIn(iris, shift=UP))
        self.limpiar()

        # ================= 3. CÓMO DIVIDE =================
        self.seccion(3, "Cómo divide los datos")
        ax = ejes_tienda().shift(LEFT * 3.0 + DOWN * 0.1)
        xl = T("PageValues →", 20, color=GRIS).next_to(ax, DOWN, buff=0.1)
        yl = T("minutos →", 20, color=GRIS).rotate(PI / 2).next_to(ax, LEFT, buff=0.1)
        datos_p, ruido = puntos_tienda()
        pts = VGroup(*[Dot(ax.c2p(x, y), radius=0.08, color=VERDE if c else ROJO) for x, y, c in datos_p])
        with self.voz("Ahora miremos el árbol desde otro ángulo. Cada punto es una visita. Hacia la derecha, más PageValues. Hacia arriba, más minutos mirando productos. Verde compra, rojo no compra."):
            self.play(Create(ax), FadeIn(xl), FadeIn(yl))
            self.play(LaggedStart(*[FadeIn(p, scale=2) for p in pts], lag_ratio=0.04), run_time=2)
        r_raiz = nodo("¿PageValues ≤ 3?", AMARILLO, 20).move_to(RIGHT * 3.6 + UP * 2.0)
        corte1 = Line(ax.c2p(3, 0), ax.c2p(3, 10), color=AMARILLO, stroke_width=4)
        z_izq = zona(ax, 0, 3, 0, 10, ROJO)
        with self.voz("Primera pregunta: ¿PageValues es menor o igual que tres? En el dibujo, eso es una línea recta vertical. Todo lo de la izquierda queda en un grupo, casi todo rojo."):
            self.play(FadeIn(r_raiz))
            self.play(Create(corte1), run_time=1.2)
            self.play(FadeIn(z_izq))
        h1 = nodo("No compra", ROJO, 18, hoja=True).move_to(RIGHT * 1.9 + UP * 0.5)
        n2b = nodo("¿Minutos ≤ 4?", AZUL, 20).move_to(RIGHT * 5.0 + UP * 0.5)
        corte2 = Line(ax.c2p(3, 4), ax.c2p(10, 4), color=AZUL, stroke_width=4)
        z_ab = zona(ax, 3, 10, 0, 4, ROJO)
        z_ar = zona(ax, 3, 10, 4, 10, VERDE)
        h2 = nodo("No compra", ROJO, 18, hoja=True).move_to(RIGHT * 3.6 + DOWN * 1.1)
        h3 = nodo("Compra", VERDE, 18, hoja=True).move_to(RIGHT * 5.8 + DOWN * 1.1)
        with self.voz("Segunda pregunta, solo en el grupo de la derecha: ¿ha mirado productos cuatro minutos o menos? Ahora la línea es horizontal. Arriba a la derecha queda la zona verde: los que compran."):
            self.play(FadeIn(h1), FadeIn(rama(r_raiz, h1, "sí")))
            self.play(FadeIn(n2b), FadeIn(rama(r_raiz, n2b, "no")))
            self.play(Create(corte2), run_time=1.2)
            self.play(FadeIn(z_ab), FadeIn(z_ar), FadeIn(h2), FadeIn(h3), FadeIn(rama(n2b, h2, "sí")), FadeIn(rama(n2b, h3, "no")))
        with self.voz("Cada pregunta traza una línea, y siempre es horizontal o vertical: perpendicular a los ejes. Porque cada pregunta mira una sola variable cada vez: ¿variable mayor que umbral?"):
            self.play(Indicate(corte1, scale_factor=1.05), Indicate(corte2, scale_factor=1.05))
        self.decir("El objetivo de cada corte es que en cada zona queden visitas parecidas, de la misma clase. A eso se le llama grupos más homogéneos. Homogéneo significa del mismo tipo, como un cajón donde solo hay calcetines.")
        self.decir("Por eso las fronteras de un árbol parecen una escalera, hechas de trozos rectos. Nunca son líneas inclinadas ni curvas.")
        self.limpiar()
        fe = self.ficha("¿Hay que escalar los datos?", "No. El árbol solo pregunta «¿mayor que X?». Midas en minutos o en segundos, el orden de las visitas no cambia.", "📏", NARANJA)
        with self.voz("Una consecuencia, que sale en el notebook: los árboles no necesitan escalar los datos. Escalar es poner todas las columnas en la misma escala, algo obligatorio en KNN. El árbol solo pregunta si algo es mayor o menor que un número: quien estuvo más tiempo sigue estando por encima, lo midas en minutos o en segundos."):
            self.play(FadeIn(fe, shift=UP))
        self.limpiar()

        # ================= 4. IMPUREZA =================
        self.seccion(4, "Impureza: Gini y entropía")
        self.decir("¿Pero cómo sabe el árbol qué pregunta hacer? Vamos con bolas de colores. Verde, una visita que compra. Roja, una que no.")
        mezcla = caja_bolas(5, 5).shift(LEFT * 3.5 + UP * 0.5)
        pura = caja_bolas(10, 0).shift(RIGHT * 3.5 + UP * 0.5)
        tm = T("Nodo impuro", 30, color=NARANJA).next_to(mezcla, UP)
        tp = T("Nodo puro", 30, color=VERDE).next_to(pura, UP)
        dm = T("mezcla clases distintas", 24, color=GRIS).next_to(mezcla, DOWN)
        dp = T("una sola clase · impureza = 0", 24, color=GRIS).next_to(pura, DOWN)
        with self.voz("Esta caja está muy mezclada: mitad verdes, mitad rojas. Es un nodo impuro. Si sacas una bola, no sabes qué color saldrá."):
            self.play(FadeIn(mezcla), Write(tm), FadeIn(dm))
        with self.voz("Esta otra es pura: todas verdes, una sola clase. Su impureza es cero. Es lo ideal para una hoja: ahí no hay duda."):
            self.play(FadeIn(pura), Write(tp), FadeIn(dp))
        fi = T("El árbol prueba TODAS las preguntas posibles y elige la que más reduce la impureza", 24, color=AMARILLO).to_edge(DOWN, buff=1.2)
        with self.voz("La impureza mide eso: cuánta mezcla hay en un nodo. Y la regla del árbol es: prueba todas las divisiones posibles y quédate con la que más reduce la impureza."):
            self.play(Write(fi))
        self.limpiar()

        formula = T("Gini = 1 − Σ p²", 44, color=AMARILLO).shift(UP * 2.4)
        sub = T("p = proporción de cada clase · Σ = suma", 24, color=GRIS).next_to(formula, DOWN, buff=0.15)
        with self.voz("La forma más usada de medir la impureza es el índice de Gini. La fórmula: uno menos la suma de las proporciones al cuadrado. La sigma solo significa sumar. Parece rara, pero vamos a calcularla tres veces y verás que es fácil."):
            self.play(Write(formula))
            self.play(FadeIn(sub))
        c1 = caja_bolas(5, 5).shift(LEFT * 4.3 + UP * 0.4)
        c2 = caja_bolas(10, 0).shift(UP * 0.4)
        c3 = caja_bolas(8, 2).shift(RIGHT * 4.3 + UP * 0.4)
        k1 = VGroup(T("50 % y 50 %", 24, color=GRIS), T("1 − (0,5² + 0,5²)", 24), T("= 1 − (0,25 + 0,25)", 24), T("= 0,5", 32, color=NARANJA, weight=BOLD)).arrange(DOWN, buff=0.1).next_to(c1, DOWN, buff=0.25)
        k2 = VGroup(T("100 % y 0 %", 24, color=GRIS), T("1 − (1² + 0²)", 24), T("= 1 − 1", 24), T("= 0", 32, color=VERDE, weight=BOLD)).arrange(DOWN, buff=0.1).next_to(c2, DOWN, buff=0.25)
        k3 = VGroup(T("80 % y 20 %", 24, color=GRIS), T("1 − (0,8² + 0,2²)", 24), T("= 1 − (0,64 + 0,04)", 24), T("= 0,32", 32, color=AMARILLO, weight=BOLD)).arrange(DOWN, buff=0.1).next_to(c3, DOWN, buff=0.25)
        with self.voz("Caja uno: cinco verdes y cinco rojas. Proporciones: cero coma cinco y cero coma cinco. Al cuadrado, cero coma veinticinco cada una. Suman cero coma cinco. Uno menos cero coma cinco: Gini cero coma cinco. Con dos clases, es la mezcla máxima."):
            self.play(FadeIn(c1))
            self.play(LaggedStart(*[Write(k) for k in k1], lag_ratio=0.5), run_time=3)
        with self.voz("Caja dos: todas verdes. Proporción uno. Uno al cuadrado es uno. Uno menos uno: cero. Nodo puro."):
            self.play(FadeIn(c2))
            self.play(LaggedStart(*[Write(k) for k in k2], lag_ratio=0.5), run_time=2.5)
        with self.voz("Caja tres: ocho verdes y dos rojas. Cero coma ocho al cuadrado, cero coma sesenta y cuatro. Cero coma dos al cuadrado, cero coma cero cuatro. Uno menos cero coma sesenta y ocho: cero coma treinta y dos. Bastante limpia."):
            self.play(FadeIn(c3))
            self.play(LaggedStart(*[Write(k) for k in k3], lag_ratio=0.5), run_time=3)
        self.decir("Resumiendo: cuanto más cerca de cero, más puro. Cuanto más cerca de cero coma cinco, más mezclado.")
        self.limpiar()

        # división ponderada
        self.decir("Pero una pregunta crea dos cajas, no una. ¿Cómo se puntúa? Con la media de los Gini de las dos cajas, pero ponderada. Ponderada significa que cada caja cuenta según cuántas visitas tiene.")
        top = caja_bolas(4, 6).shift(UP * 2.2)
        gtop = T("10 visitas · Gini 0,48", 22, color=GRIS).next_to(top, RIGHT, buff=0.3)
        q = T("¿PageValues > 0?", 24, color=AMARILLO).next_to(top, LEFT, buff=0.3)
        izq = caja_bolas(4, 2, cols=3).shift(LEFT * 3 + UP * 0.3)
        der = caja_bolas(0, 4, cols=2).shift(RIGHT * 3 + UP * 0.3)
        fi1, fi2 = Arrow(top.get_bottom(), izq.get_top(), buff=0.1, color=GRIS), Arrow(top.get_bottom(), der.get_top(), buff=0.1, color=GRIS)
        gi = VGroup(T("6 visitas: 4 sí, 2 no", 22), T("1 − (0,67² + 0,33²) = 0,44", 22, color=NARANJA)).arrange(DOWN, buff=0.08).next_to(izq, DOWN, buff=0.2)
        gd = VGroup(T("4 visitas: 0 sí, 4 no", 22), T("Gini = 0 (puro)", 22, color=VERDE)).arrange(DOWN, buff=0.08).next_to(der, DOWN, buff=0.2)
        with self.voz("Tenemos diez visitas: cuatro compran y seis no. Su Gini es cero coma cuarenta y ocho. Probamos la pregunta: ¿PageValues es mayor que cero?"):
            self.play(FadeIn(top), FadeIn(gtop))
            self.play(Write(q))
        with self.voz("A un lado van seis visitas: cuatro compran y dos no. Gini cero coma cuarenta y cuatro. Al otro lado, cuatro visitas que no compran: puro, Gini cero."):
            self.play(GrowArrow(fi1), GrowArrow(fi2), TransformFromCopy(top, VGroup(izq, der)), run_time=1.5)
            self.play(FadeIn(gi), FadeIn(gd))
        pond = T("6/10 × 0,44  +  4/10 × 0  ≈  0,27", 32, color=AMARILLO).shift(DOWN * 1.9)
        with self.voz("Media ponderada: la caja de seis pesa seis de diez, y la de cuatro pesa cuatro de diez. Seis décimos por cero coma cuarenta y cuatro, más cuatro décimos por cero: unos cero coma veintisiete."):
            self.play(Write(pond), run_time=2)
        mej = T("0,48  →  0,27   ¡baja la impureza!", 28, color=VERDE).next_to(pond, DOWN, buff=0.2)
        with self.voz("Antes teníamos cero coma cuarenta y ocho, y después cero coma veintisiete. La impureza ha bajado mucho: es una buena pregunta."):
            self.play(FadeIn(mej, shift=UP * 0.2))
        self.limpiar()
        a1, a2 = caja_bolas(2, 3, r=0.14), caja_bolas(2, 3, r=0.14)
        VGroup(a1, a2).arrange(RIGHT, buff=0.5).shift(LEFT * 3.3 + UP * 0.6)
        b1, b2 = caja_bolas(4, 2, cols=3, r=0.14), caja_bolas(0, 4, cols=2, r=0.14)
        VGroup(b1, b2).arrange(RIGHT, buff=0.5).shift(RIGHT * 3.3 + UP * 0.6)
        ta = T("¿Es fin de semana?", 26, color=AZUL).next_to(VGroup(a1, a2), UP, buff=0.4)
        tb = T("¿PageValues > 0?", 26, color=AZUL).next_to(VGroup(b1, b2), UP, buff=0.4)
        ga = T("0,48 y 0,48  →  0,48 (no mejora)", 24, color=ROJO).next_to(VGroup(a1, a2), DOWN, buff=0.4)
        gb = T("0,44 y 0  →  0,27", 24, color=VERDE).next_to(VGroup(b1, b2), DOWN, buff=0.4)
        with self.voz("Comparemos con otra pregunta: ¿es fin de semana? Deja dos cajas igual de mezcladas que al principio. Gini cero coma cuarenta y ocho. No ha servido de nada."):
            self.play(Write(ta), FadeIn(a1), FadeIn(a2))
            self.play(Write(ga))
        with self.voz("El árbol hace esta cuenta con todas las preguntas posibles y se queda con la que deja el número más bajo. Aquí gana PageValues."):
            self.play(Write(tb), FadeIn(b1), FadeIn(b2))
            self.play(Write(gb))
            self.play(Create(SurroundingRectangle(VGroup(tb, b1, b2, gb), color=VERDE, buff=0.2)))
        self.limpiar()
        fen = self.ficha("Entropía", "Otra forma de medir la mezcla, muy parecida al Gini: 0 si es puro y 1 si es mitad y mitad. Se elige con criterion.", "🌀", MORADO)
        with self.voz("En las diapositivas sale otro criterio: la entropía. En una frase: es otra medida del desorden, que vale cero si el nodo es puro y uno si está mitad y mitad. Gini o entropía suelen dar árboles casi iguales. Y como dice el profesor, no hace falta saberse las fórmulas para usarlos."):
            self.play(FadeIn(fen, shift=UP))
        self.limpiar()

        # ================= 5. CRECIMIENTO =================
        self.seccion(5, "Cómo crece el árbol, paso a paso")
        pasos = VGroup()
        for emo, txt in [("🔍", "Evaluar\ndivisiones"), ("⚖️", "Seleccionar\nla mejor"), ("🌿", "Repetir en\ncada rama"), ("🛑", "Detener el\ncrecimiento")]:
            circ = Circle(radius=0.95, color=AZUL, stroke_width=4, fill_color="#1e293b", fill_opacity=1)
            e = E(emo, 70).move_to(circ)
            t = VGroup(*[T(l, 24) for l in txt.split("\n")]).arrange(DOWN, buff=0.05).next_to(circ, DOWN, buff=0.25)
            pasos.add(VGroup(circ, e, t))
        pasos.arrange(RIGHT, buff=0.8).shift(UP * 0.5)
        fls = VGroup(*[Arrow(a[0].get_right(), b[0].get_left(), buff=0.08, color=GRIS) for a, b in zip(pasos[:-1], pasos[1:])])
        with self.voz("El árbol crece siguiendo cuatro pasos. Uno: evalúa todas las divisiones posibles, haciendo la cuenta del Gini como acabamos de ver."):
            self.play(FadeIn(pasos[0], scale=0.8))
        with self.voz("Dos: selecciona la mejor, la que más baja la impureza. Tres: repite lo mismo dentro de cada rama, una y otra vez."):
            self.play(GrowArrow(fls[0]), FadeIn(pasos[1], scale=0.8))
            self.play(GrowArrow(fls[1]), FadeIn(pasos[2], scale=0.8))
        vuelta = CurvedArrow(pasos[2][0].get_top() + UP * 0.05, pasos[0][0].get_top() + UP * 0.05, angle=PI / 2.5, color=AMARILLO)
        with self.voz("Y cuatro: se detiene cuando se cumple una condición de parada. Por ejemplo: el nodo ya es puro, o se ha llegado a la profundidad máxima, o quedan muy pocas visitas para seguir partiendo."):
            self.play(Create(vuelta))
            self.play(GrowArrow(fls[2]), FadeIn(pasos[3], scale=0.8))
        self.limpiar()
        fg = self.ficha("Greedy (codicioso)", "En cada paso coge la mejor opción de ESE momento, sin pensar en el árbol completo.", "🍰", AMARILLO).shift(UP * 1.3)
        with self.voz("A esta forma de crecer se le llama greedy, que en inglés significa codicioso, glotón. En cada paso coge la mejor división de ese momento, sin pensar en cómo quedará el árbol entero."):
            self.play(FadeIn(fg, shift=UP))
        colas = VGroup(*[VGroup(*[E("🧍", 40) for _ in range(n)]).arrange(LEFT, buff=0.05) for n in (2, 4, 3)]).arrange(DOWN, buff=0.3, aligned_edge=LEFT).shift(DOWN * 1.5 + LEFT * 1)
        cajas = VGroup(*[E("🛒", 45).next_to(c, LEFT, buff=0.3) for c in colas])
        yo = E("🙋", 50).next_to(colas[0], RIGHT, buff=0.3)
        with self.voz("Es como en el súper: te pones en la cola que ahora mismo parece más corta. Suele salir bien, aunque no siempre es la mejor de verdad. Es rápido, y por eso funciona."):
            self.play(FadeIn(colas), FadeIn(cajas))
            self.play(FadeIn(yo, shift=LEFT))
        self.limpiar()

        # ================= 6. HIPERPARÁMETROS =================
        self.seccion(6, "Hiperparámetros, profundidad y poda")
        fh = self.ficha("Hiperparámetro", "Un ajuste que eliges TÚ antes de entrenar, como la temperatura del horno. Las preguntas las aprende el árbol solo.", "🎛️", AMARILLO)
        with self.voz("Si dejamos crecer el árbol sin freno, sigue partiendo hasta que cada hoja tiene una sola visita. Para controlarlo usamos hiperparámetros."):
            self.play(FadeIn(fh, shift=UP))
        with self.voz("Un hiperparámetro es un ajuste que eliges tú antes de entrenar, como la temperatura del horno antes de meter el pastel. Las preguntas y los umbrales los aprende el árbol solo; estos ajustes no."):
            self.play(Indicate(fh[1][1][0], color=AMARILLO))
        self.limpiar()
        hp = VGroup(
            VGroup(C("max_depth", 26), T("cuántos pisos de preguntas, como mucho", 24)),
            VGroup(C("min_samples_split", 26), T("visitas mínimas para poder partir un nodo", 24)),
            VGroup(C("min_samples_leaf", 26), T("visitas mínimas en cada hoja", 24)),
            VGroup(C("max_features", 26), T("cuántas variables puede mirar en cada corte", 24)),
            VGroup(C("criterion", 26), T("cómo mide la mezcla: 'gini' o 'entropy'", 24)),
        )
        for f in hp:
            f[0].move_to(LEFT * 6.3, aligned_edge=LEFT)
            f[1].move_to(LEFT * 0.4, aligned_edge=LEFT)
        hp.arrange(DOWN, buff=0.42).shift(UP * 0.3)
        for f in hp:
            f[0].set_x(-6.3 + f[0].width / 2)
            f[1].set_x(-0.6 + f[1].width / 2)
        textos = [
            "Los cinco de la diapositiva. Max depth, profundidad máxima: cuántos pisos de preguntas seguidas puede tener. Con cuatro, como mucho cuatro preguntas antes de responder.",
            "Min samples split: el mínimo de visitas que debe tener un nodo para poder dividirse. Si pones veinte, un grupo de diez ya no se parte.",
            "Min samples leaf: el mínimo de visitas en cada hoja. Así no hay hojas con una sola visita rara.",
            "Max features: cuántas variables puede mirar el árbol en cada división. Esto será clave en Random Forest.",
            "Y criterion: el criterio para medir la impureza, Gini o entropía.",
        ]
        for f, tx in zip(hp, textos):
            with self.voz(tx):
                self.play(FadeIn(f, shift=RIGHT * 0.3))
        self.decir("Ajustar bien estos botones es la clave para que el árbol aprenda lo justo: ni poco ni demasiado.")
        self.limpiar()

        # profundidad
        paneles = VGroup()
        datos_p, ruido = puntos_tienda()
        titulos = [("Poco profundo", GRIS), ("Adecuado", VERDE), ("Muy profundo", ROJO)]
        for k in range(3):
            a = ejes_tienda(3.4, 2.8)
            g = VGroup(a)
            if k == 0:
                g.add(zona(a, 0, 3, 0, 10, ROJO), zona(a, 3, 10, 0, 10, VERDE), Line(a.c2p(3, 0), a.c2p(3, 10), color=AMARILLO))
            else:
                g.add(zona(a, 0, 3, 0, 10, ROJO), zona(a, 3, 10, 0, 4, ROJO), zona(a, 3, 10, 4, 10, VERDE),
                      Line(a.c2p(3, 0), a.c2p(3, 10), color=AMARILLO), Line(a.c2p(3, 4), a.c2p(10, 4), color=AMARILLO))
            if k == 2:
                for x, y, c in ruido:
                    g.add(zona(a, x - 0.5, x + 0.5, y - 0.6, y + 0.6, VERDE if c else ROJO, 0.55))
            g.add(*[Dot(a.c2p(x, y), radius=0.05, color=VERDE if c else ROJO) for x, y, c in datos_p])
            t = T(titulos[k][0], 26, color=titulos[k][1], weight=BOLD).next_to(a, UP, buff=0.15)
            g.add(t)
            paneles.add(g)
        paneles.arrange(RIGHT, buff=0.5).shift(UP * 0.9)
        notas = [VGroup(T("simple y fácil de leer", 20), T("no capta el patrón", 20), T("underfitting", 22, color=GRIS)),
                 VGroup(T("equilibrio", 20), T("capta lo importante", 20), T("va bien con datos nuevos", 22, color=VERDE)),
                 VGroup(T("memoriza el train", 20), T("fronteras rarísimas", 20), T("overfitting", 22, color=ROJO))]
        for n, p in zip(notas, paneles):
            n.arrange(DOWN, buff=0.08).next_to(p, DOWN, buff=0.2)
        with self.voz("Mira tres árboles con las mismas visitas. El poco profundo hace un solo corte. Es simple y se lee fácil, pero se deja muchos compradores fuera. Aprende demasiado poco: eso es subajuste, o underfitting."):
            self.play(FadeIn(paneles[0]), FadeIn(notas[0]))
        with self.voz("El adecuado hace dos cortes y capta el patrón importante. Ignora los tres puntos raros, que son casualidades, lo que llamamos ruido. Con visitas nuevas funcionará bien."):
            self.play(FadeIn(paneles[1]), FadeIn(notas[1]))
        with self.voz("Y el muy profundo sigue cortando hasta hacer una cajita para cada punto raro. Se ha aprendido el entrenamiento de memoria, casualidades incluidas. Eso es sobreajuste, overfitting: acierta todo en lo que ya ha visto y falla con lo nuevo."):
            self.play(FadeIn(paneles[2]), FadeIn(notas[2]))
        self.limpiar()
        fo = self.ficha("Overfitting (sobreajuste)", "Aprender de memoria, hasta las casualidades. Como el loro que repite sin entender.", "🦜", ROJO).shift(UP * 1.5)
        fu = self.ficha("Underfitting (subajuste)", "Aprender demasiado poco. Falla en el entrenamiento Y con datos nuevos.", "😴", GRIS).shift(DOWN * 1.3)
        with self.voz("Recuerda las dos palabras. Overfitting: como un loro que repite de memoria pero no entiende nada."):
            self.play(FadeIn(fo, shift=UP))
        with self.voz("Underfitting: como estudiar solo el índice del libro. Falla en todo. Buscamos el punto medio."):
            self.play(FadeIn(fu, shift=UP))
        self.limpiar()

        axd = Axes(x_range=[0, 15, 5], y_range=[0.6, 1.0, 0.1], x_length=7.5, y_length=3.9, tips=False,
                   axis_config={"color": GRIS}).shift(LEFT * 1.2 + DOWN * 0.2)
        trc = axd.plot(lambda d: 0.78 + 0.22 * (1 - np.exp(-(d - 1) / 3)), x_range=[1, 15], color=AZUL, stroke_width=5)
        tec = axd.plot(lambda d: 0.86 - 0.004 * (d - 5) ** 2 if d < 5 else 0.86 - 0.0025 * (d - 5) ** 1.5, x_range=[1, 15], color=NARANJA, stroke_width=5)
        lx = T("max_depth →", 22, color=GRIS).next_to(axd, DOWN, buff=0.1)
        ly = T("acierto", 22, color=GRIS).rotate(PI / 2).next_to(axd, LEFT, buff=0.1)
        ley = VGroup(T("train (lo ya visto)", 22, color=AZUL), T("validación (lo nuevo)", 22, color=NARANJA)).arrange(DOWN, aligned_edge=LEFT).next_to(axd, RIGHT, buff=0.3).shift(UP * 1)
        with self.voz("Esto es lo que hace el notebook: entrenar árboles con profundidad uno, dos, tres... hasta veinte, y apuntar las notas. La línea azul es la nota con los datos de entrenamiento: sube y sube hasta el cien por cien."):
            self.play(Create(axd), FadeIn(lx), FadeIn(ly))
            self.play(Create(trc), FadeIn(ley[0]), run_time=2)
        lin = DashedLine(axd.c2p(5, 0.6), axd.c2p(5, 1.0), color=VERDE)
        tl = T("profundidad adecuada", 22, color=VERDE).next_to(lin, UP, buff=0.05)
        with self.voz("La naranja es la nota con datos que no ha visto. Sube al principio, llega a un máximo y luego baja: a partir de ahí el árbol está memorizando. La mejor profundidad es la del pico de la naranja, no la de la azul."):
            self.play(Create(tec), FadeIn(ley[1]), run_time=2)
            self.play(Create(lin), FadeIn(tl))
        self.limpiar()

        # poda
        self.decir("¿Cómo se controla el sobreajuste? Con poda. Podar es lo que hace un jardinero: cortar las ramas que sobran para que el árbol crezca sano.")
        lista_p = self.lista([
            ("📐", "Limitar la profundidad: max_depth"),
            ("👥", "Exigir más visitas por nodo: min_samples_split"),
            ("🍃", "Mínimo de visitas por hoja: min_samples_leaf"),
            ("✂️", "Podar ramas poco útiles: ccp_alpha"),
            ("🧪", "Validar con datos no vistos"),
        ], size=27, buff=0.32).shift(UP * 0.2)
        with self.voz("Cinco maneras, como en la diapositiva. Las tres primeras ya las conoces: limitar la profundidad, exigir un mínimo de visitas para partir un nodo y un mínimo de visitas en cada hoja."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in lista_p[:3]], lag_ratio=0.4), run_time=2.5)
        with self.voz("La cuarta es podar de verdad: dejar crecer el árbol y luego cortar las ramas que casi no mejoran nada. Se hace con ccp alpha. Y la quinta: comprobarlo siempre con datos que el árbol no ha visto."):
            self.play(FadeIn(lista_p[3], shift=RIGHT * 0.3))
            self.play(FadeIn(lista_p[4], shift=RIGHT * 0.3))
        self.limpiar()

        # animación de poda
        R = nodo("¿PageValues ≤ 0?", AMARILLO, 18).move_to(UP * 2.2 + LEFT * 2.5)
        A = nodo("No compra", ROJO, 18, hoja=True).move_to(UP * 0.7 + LEFT * 4.5)
        B = nodo("¿Minutos ≤ 8?", AZUL, 18).move_to(UP * 0.7 + LEFT * 0.6)
        B1 = nodo("No compra", ROJO, 18, hoja=True).move_to(DOWN * 0.8 + LEFT * 2.2)
        B2 = nodo("¿Mes = Nov?", AZUL, 18).move_to(DOWN * 0.8 + RIGHT * 1.0)
        poda = VGroup()
        P1 = nodo("¿Navegador = 3?", MORADO, 16).move_to(LEFT * 4.5 + DOWN * 0.8)
        P1a = nodo("Compra", VERDE, 16, hoja=True).move_to(LEFT * 5.5 + DOWN * 2.1)
        P1b = nodo("No", ROJO, 16, hoja=True).move_to(LEFT * 3.7 + DOWN * 2.1)
        B2a = nodo("Compra", VERDE, 16, hoja=True).move_to(DOWN * 2.1 + RIGHT * 0.2)
        B2b = nodo("¿Finde?", MORADO, 16).move_to(DOWN * 2.1 + RIGHT * 2.0)
        poda.add(P1, P1a, P1b, rama(A, P1), rama(P1, P1a), rama(P1, P1b), B2b, rama(B2, B2b))
        base_a = VGroup(R, A, B, B1, B2, B2a, rama(R, A), rama(R, B), rama(B, B1), rama(B, B2), rama(B2, B2a))
        with self.voz("Mira este árbol. Algunas ramas tienen sentido. Pero otras, como esta del navegador o la del fin de semana, solo sirven para acertar dos o tres visitas concretas del entrenamiento."):
            self.play(FadeIn(base_a), FadeIn(poda))
            self.play(Indicate(P1, color=MORADO), Indicate(B2b, color=MORADO))
        tij = E("✂️", 70).next_to(P1, RIGHT, buff=0.2)
        with self.voz("Ccp alpha le pone un precio a cada rama. Si una rama no mejora lo suficiente para pagar su precio, se corta. Cuanto más alto el alpha, más ramas se cortan y más pequeño queda el árbol."):
            self.play(FadeIn(tij, scale=0.5))
            self.play(tij.animate.next_to(B2b, RIGHT, buff=0.2), FadeOut(VGroup(P1, P1a, P1b, poda[3], poda[4], poda[5])), run_time=1.2)
            self.play(FadeOut(VGroup(B2b, poda[7])), FadeOut(tij))
        cajav = VGroup(VGroup(Rectangle(width=4.2, height=0.6, fill_color=AZUL, fill_opacity=0.6, stroke_width=0), T("train: estudiar", 20)),
                       VGroup(Rectangle(width=1.3, height=0.6, fill_color=NARANJA, fill_opacity=0.6, stroke_width=0), T("validación", 18)),
                       VGroup(Rectangle(width=1.3, height=0.6, fill_color=ROJO, fill_opacity=0.6, stroke_width=0), T("test", 18)))
        for g in cajav:
            g[1].move_to(g[0])
        cajav.arrange(RIGHT, buff=0.05).move_to(RIGHT * 3.4 + UP * 2.4)
        with self.voz("Y siempre: compara la nota de entrenamiento con la de validación, o mejor, con validación cruzada. El test se guarda bajo llave para la evaluación final. Un árbol más grande no siempre es mejor: solo vale la pena si mejora en validación."):
            self.play(FadeIn(cajav, shift=DOWN * 0.2))
            self.play(Indicate(cajav[1], color=NARANJA))
        self.limpiar()
        lineas = [
            "from sklearn.tree import DecisionTreeClassifier",
            "",
            "arbol = DecisionTreeClassifier(max_depth=5,",
            "                               min_samples_leaf=20,",
            "                               criterion='gini',",
            "                               ccp_alpha=0.001,",
            "                               random_state=42)",
            "arbol.fit(X_train, y_train)",
        ]
        c = codigo(lineas, 24).shift(UP * 0.5)
        fl_c = c[1]
        self.play(FadeIn(c))
        expl = [([2], "En el código de tu práctica se ve así. Max depth cinco: como mucho cinco pisos."),
                ([3, 4], "Al menos veinte visitas por hoja, y medir la mezcla con Gini."),
                ([5], "Un poquito de poda con ccp alpha."),
                ([6, 7], "Random state es la semilla del azar: con el mismo número, sale siempre el mismo árbol. Y fit entrena con los datos de entrenamiento.")]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[fl_c[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()

        # ================= 7. REGRESIÓN, VENTAJAS =================
        self.seccion(7, "Árboles para regresión; ventajas y límites")
        axr = Axes(x_range=[40, 140, 20], y_range=[100, 350, 50], x_length=7.5, y_length=4.2, tips=False,
                   axis_config={"color": GRIS}).shift(LEFT * 1.0 + UP * 0.2)
        nums_r = VGroup(*[T(str(v), 18, color=GRIS).next_to(axr.c2p(v, 100), DOWN, buff=0.12) for v in range(40, 141, 20)],
                        *[T(str(v), 18, color=GRIS).next_to(axr.c2p(40, v), LEFT, buff=0.12) for v in range(100, 351, 50)])
        lxr = T("superficie (m²)", 20, color=GRIS).next_to(axr, DOWN, buff=0.45)
        lyr = T("precio (miles de €)", 20, color=GRIS).next_to(axr, UP, buff=0.1).align_to(axr, LEFT)
        casas = [(48, 150), (55, 170), (62, 160), (66, 175), (75, 200), (82, 215), (88, 205), (95, 225),
                 (105, 270), (115, 285), (125, 280), (135, 300)]
        dots = VGroup(*[Dot(axr.c2p(x, y), radius=0.08, color=AZUL) for x, y in casas])
        with self.voz("El árbol también predice números. Esto es regresión. El ejemplo de la diapositiva: el precio de viviendas. Cada punto es una casa: a la derecha, más metros; arriba, más cara."):
            self.play(Create(axr), FadeIn(nums_r), FadeIn(lxr), FadeIn(lyr))
            self.play(LaggedStart(*[FadeIn(d, scale=2) for d in dots], lag_ratio=0.08), run_time=1.5)
        cortes = VGroup(DashedLine(axr.c2p(70, 100), axr.c2p(70, 350), color=AMARILLO), DashedLine(axr.c2p(100, 100), axr.c2p(100, 350), color=AMARILLO))
        with self.voz("El árbol divide por umbrales, igual que antes: ¿menos de setenta metros? ¿Menos de cien? Quedan tres grupos de casas."):
            self.play(Create(cortes), run_time=1.5)
        medias = [(40, 70, 164), (70, 100, 211), (100, 140, 284)]
        escal = VGroup(*[Line(axr.c2p(a, m), axr.c2p(b, m), color=NARANJA, stroke_width=6) for a, b, m in medias])
        etm = VGroup(*[T(f"{m}", 22, color=NARANJA).next_to(l, UP, buff=0.08) for (a, b, m), l in zip(medias, escal)])
        with self.voz("¿Y qué predice cada hoja? La media de las casas de entrenamiento que hay dentro. Las pequeñas valen de media ciento sesenta y cuatro mil euros, las medianas doscientos once mil, y las grandes doscientos ochenta y cuatro mil."):
            self.play(LaggedStart(*[Create(l) for l in escal], lag_ratio=0.4), FadeIn(etm), run_time=2.5)
        rl = axr.plot(lambda x: 85 + 1.6 * x, x_range=[40, 140], color=VERDE, stroke_width=3)
        trl = VGroup(T("árbol: escalones", 22, color=NARANJA), T("regresión lineal: recta", 22, color=VERDE)).arrange(DOWN, aligned_edge=LEFT).next_to(axr, RIGHT, buff=0.3)
        with self.voz("Por eso la predicción de un árbol es escalonada: todas las casas de una misma hoja reciben el mismo precio. Fíjate en la diferencia con la regresión lineal, que es una recta continua."):
            self.play(Create(rl), FadeIn(trl))
        nueva = Dot(axr.c2p(85, 100), color=WHITE, radius=0.1)
        pr = T("85 m² → 211.000 €", 24, color=NARANJA).next_to(axr.c2p(85, 240), UP, buff=0.3)
        with self.voz("Una casa nueva de ochenta y cinco metros cae en la hoja del medio: el árbol dice doscientos once mil euros. Una de noventa y cinco, también doscientos once mil: mismo escalón."):
            self.play(FadeIn(nueva))
            self.play(nueva.animate.move_to(axr.c2p(85, 211)))
            self.play(Write(pr))
        self.limpiar()

        ven = VGroup(T("Ventajas", 32, color=VERDE, weight=BOLD),
                     *[T("✔ " + t, 23) for t in ["Muy interpretables: se dibujan y se explican",
                                                  "Captan relaciones no lineales solas",
                                                  "No necesitan escalar las variables",
                                                  "Ven combinaciones entre variables",
                                                  "Sirven para clasificar y para regresión"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        lim = VGroup(T("Limitaciones", 32, color=ROJO, weight=BOLD),
                     *[T("✘ " + t, 23) for t in ["Sobreajustan fácilmente sin control",
                                                  "Inestables: cambias poco, cambia mucho",
                                                  "Fronteras en escalera",
                                                  "Uno solo predice peor que un ensemble"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        VGroup(ven, lim).arrange(RIGHT, buff=0.7, aligned_edge=UP).shift(UP * 0.4)
        with self.voz("Ventajas de los árboles. Se entienden: puedes dibujarlos y explicarlos. Captan relaciones que no son una línea recta, sin que tú hagas nada."):
            self.play(FadeIn(ven[0]), FadeIn(ven[1]), FadeIn(ven[2]))
        with self.voz("No hace falta escalar. Ven combinaciones entre variables, por ejemplo: PageValues alto y además noviembre. Y valen para clasificación y para regresión."):
            self.play(LaggedStart(*[FadeIn(v, shift=RIGHT * 0.2) for v in ven[3:]], lag_ratio=0.4))
        with self.voz("Limitaciones. Sobreajustan con facilidad si no los controlas. Sus fronteras son escaleras. Y un árbol solo suele predecir peor que los métodos ensemble, que veremos ahora."):
            self.play(FadeIn(lim[0]), FadeIn(lim[1]), FadeIn(lim[3]), FadeIn(lim[4]))
        with self.voz("Y la más importante: son inestables. Mira."):
            self.play(FadeIn(lim[2]), Indicate(lim[2], color=ROJO))
        self.limpiar()
        t1 = mini_arbol("¿PageValues ≤ 0?").shift(LEFT * 3.5 + UP * 0.5)
        t2 = mini_arbol("¿ExitRates > 0,05?", MORADO).shift(RIGHT * 3.5 + UP * 0.5)
        l1 = T("datos de hoy", 24, color=GRIS).next_to(t1, DOWN, buff=0.4)
        l2 = T("cambias unas pocas visitas", 24, color=GRIS).next_to(t2, DOWN, buff=0.4)
        fl12 = Arrow(t1.get_right(), t2.get_left(), buff=0.3, color=AMARILLO)
        with self.voz("Entrenas un árbol con tus datos y sale esta raíz. Cambias unas pocas visitas, y el árbol nuevo puede empezar por una pregunta totalmente distinta, y todo lo de abajo cambia. Pequeños cambios en los datos, árboles muy distintos."):
            self.play(FadeIn(t1), FadeIn(l1))
            self.play(GrowArrow(fl12))
            self.play(FadeIn(t2), FadeIn(l2))
        self.limpiar()

        # ================= 8. RANDOM FOREST =================
        self.seccion(8, "Random Forest: del árbol al bosque")
        self.decir("Resumiendo el problema: un árbol solo es inestable, acierta regular y tiende a memorizar. ¿La solución? No fiarse de uno: preguntar a muchos.")
        bote = E("🍬", 110).shift(LEFT * 4.3 + DOWN * 0.1)
        caras = VGroup(*[E(e, 55) for e in ["👩", "👨", "👵", "🧑", "👦", "👱"]]).arrange_in_grid(2, 3, buff=0.6).shift(RIGHT * 0.6 + UP * 0.3)
        nums = ["420", "610", "380", "560", "450", "600"]
        bocad = VGroup(*[T(n, 24, color=AMARILLO).next_to(c, UP, buff=0.1) for n, c in zip(nums, caras)])
        with self.voz("En una feria hay un bote de caramelos y la gente intenta adivinar cuántos hay. Cada persona dice un número, y casi todos fallan: unos se pasan y otros se quedan cortos."):
            self.play(FadeIn(bote, scale=0.6))
            self.play(LaggedStart(*[FadeIn(c) for c in caras], lag_ratio=0.15))
            self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bocad], lag_ratio=0.2), run_time=2)
        media = T("Media: 503   (¡había 500!)", 32, color=VERDE).shift(RIGHT * 0.6 + DOWN * 1.7)
        with self.voz("Pero si haces la media de todos, sale casi clavado: quinientos tres, y había quinientos. Los errores de unos compensan los de otros. Es la sabiduría de la multitud."):
            self.play(Write(media))
        self.limpiar()
        bosque = VGroup(*[E("🌳", 70) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.25).shift(LEFT * 3.5)
        uno = E("🌳", 110).shift(LEFT * 3.5)
        with self.voz("Random Forest, bosque aleatorio, hace lo mismo con árboles: combina muchos árboles, cada uno entrenado con datos y variables un poco diferentes, y junta sus respuestas."):
            self.play(FadeIn(uno))
            self.play(ReplacementTransform(uno, bosque), run_time=1.5)
        fe = self.ficha("Ensemble (conjunto)", "Juntar muchos modelos y combinar sus respuestas. Juntos aciertan más que cada uno solo.", "🤝", VERDE).scale(0.8).shift(RIGHT * 2.6)
        with self.voz("Juntar muchos modelos se llama ensemble, que significa conjunto, como un coro. Pero ojo: si todos los árboles fueran iguales, dirían todos lo mismo y no ganaríamos nada. Tienen que ser distintos. Para eso hay dos trucos."):
            self.play(FadeIn(fe, shift=LEFT))
        self.limpiar()

        # bootstrap
        t1 = T("Truco 1: bootstrap, muestras distintas para cada árbol", 28, color=AMARILLO).to_edge(UP, buff=0.9)
        urna = E("🗳️", 100).shift(LEFT * 4.8 + DOWN * 0.6)
        papeletas = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.08, width=0.6, height=0.6, fill_color=WHITE, fill_opacity=0.95, stroke_width=0),
                                    T(str(i + 1), 26, color=BLACK)) for i in range(6)]).arrange(RIGHT, buff=0.15).next_to(urna, UP, buff=0.3)
        with self.voz("Truco uno. Imagina que tienes solo seis visitas, y escribes cada una en una papeleta dentro de una urna."):
            self.play(Write(t1))
            self.play(FadeIn(urna), LaggedStart(*[FadeIn(p) for p in papeletas], lag_ratio=0.1))
        saca1 = [2, 5, 2, 6, 1, 5]
        saca2 = [3, 3, 4, 1, 6, 4]
        fila1 = VGroup(*[papeletas[n - 1].copy() for n in saca1]).arrange(RIGHT, buff=0.15).shift(RIGHT * 1.6 + UP * 0.8)
        fila2 = VGroup(*[papeletas[n - 1].copy() for n in saca2]).arrange(RIGHT, buff=0.15).shift(RIGHT * 1.6 + DOWN * 0.9)
        a1 = VGroup(E("🌳", 50), T("Árbol 1", 20)).arrange(DOWN, buff=0.05).next_to(fila1, LEFT, buff=0.4)
        a2 = VGroup(E("🌳", 50), T("Árbol 2", 20)).arrange(DOWN, buff=0.05).next_to(fila2, LEFT, buff=0.4)
        with self.voz("Para el árbol uno sacas una papeleta, apuntas el número y la vuelves a meter. Otra vez. Y otra. Seis veces. Como la devuelves, se llama muestreo con reemplazo."):
            self.play(FadeIn(a1))
            for k in range(6):
                self.play(TransformFromCopy(papeletas[saca1[k] - 1], fila1[k]), run_time=0.5)
        rep = VGroup(SurroundingRectangle(fila1[0], color=NARANJA), SurroundingRectangle(fila1[2], color=NARANJA),
                     SurroundingRectangle(fila1[1], color=MORADO), SurroundingRectangle(fila1[5], color=MORADO))
        falta = T("no salen: 3 y 4", 22, color=GRIS).next_to(fila1, DOWN, buff=0.15)
        with self.voz("Mira: el dos sale dos veces, el cinco también, y el tres y el cuatro no salen. Algunas visitas aparecen repetidas y otras se quedan fuera."):
            self.play(Create(rep))
            self.play(FadeIn(falta))
        with self.voz("Para el árbol dos, vuelta a empezar, y sale otra mezcla distinta. Cada árbol estudia con su propia muestra, así que cada uno aprende cosas un poco diferentes."):
            self.play(FadeIn(a2))
            for k in range(6):
                self.play(TransformFromCopy(papeletas[saca2[k] - 1], fila2[k]), run_time=0.35)
        self.limpiar()
        fb = self.ficha("Bootstrap", "Sacar ejemplos al azar devolviéndolos cada vez. Unos se repiten, otros se quedan fuera. Cada árbol, su bolsa.", "🗳️", NARANJA).shift(UP * 1.4)
        foob = self.ficha("Out-of-bag (OOB)", "Las visitas que no salieron para un árbol. Le sirven de mini-examen (oob_score=True).", "🎒", AZUL).shift(DOWN * 1.4)
        with self.voz("Recuerda: bootstrap es sacar al azar devolviendo cada vez."):
            self.play(FadeIn(fb, shift=UP))
        with self.voz("Y un detalle del notebook: las papeletas que no salieron para un árbol se llaman out of bag, fuera de la bolsa. Como ese árbol no las ha visto, sirven para hacerle un mini examen. Útil, pero no sustituye al test."):
            self.play(FadeIn(foob, shift=UP))
        self.limpiar()

        # selección de variables
        t2 = T("Truco 2: en cada corte, solo unas pocas variables al azar", 28, color=AMARILLO).to_edge(UP, buff=0.9)
        colnames = ["PageValues", "ExitRates", "BounceRates", "Minutos", "Mes", "Finde"]
        cols_g = VGroup(*[VGroup(Rectangle(width=1.85, height=2.4, fill_color=AZUL, fill_opacity=0.25, stroke_color=AZUL),
                                 T(c, 20)) for c in colnames]).arrange(RIGHT, buff=0.15).shift(UP * 0.3)
        for cg in cols_g:
            cg[1].move_to(cg[0].get_top() + DOWN * 0.3)
        with self.voz("Truco dos. Cuando un árbol va a hacer una pregunta, no le dejamos mirar todas las columnas: solo unas pocas, elegidas al azar."):
            self.play(Write(t2))
            self.play(FadeIn(cols_g))
        nn = T("Nodo 1: solo puede elegir entre ExitRates, Minutos y Finde", 24, color=GRIS).shift(DOWN * 1.6)
        nn2 = T("Nodo 2: ahora entre PageValues, BounceRates y Mes", 24, color=GRIS).shift(DOWN * 1.6)
        with self.voz("En este nodo solo puede elegir entre ExitRates, minutos y fin de semana. Aunque PageValues sea la mejor pista, aquí no está, y el árbol tiene que buscar otras."):
            self.play(*[cols_g[i].animate.set_opacity(0.15) for i in (0, 2, 4)], FadeIn(nn))
        with self.voz("En el siguiente nodo, el sorteo es otro. Así cada árbol encuentra divisiones distintas. En el código, esto lo controla max features."):
            self.play(*[cols_g[i].animate.set_opacity(1) for i in (0, 2, 4)], *[cols_g[i].animate.set_opacity(0.15) for i in (1, 3, 5)], ReplacementTransform(nn, nn2))
        self.decir("En la diapositiva lo verás con otras columnas, edad, ingresos, zona, pero la idea es la misma. Y el objetivo: que los árboles se parezcan menos entre sí. Decimos que hay menos correlación entre árboles, y el conjunto es más robusto.")
        self.limpiar()
        grid = VGroup(*[Square(0.5, stroke_color=GRIS, stroke_width=1, fill_color=AZUL, fill_opacity=0.15) for _ in range(36)]).arrange_in_grid(6, 6, buff=0)
        g1, g2 = grid.copy().shift(LEFT * 3.3 + UP * 0.3), grid.copy().shift(RIGHT * 3.3 + UP * 0.3)
        tg1 = T("Bootstrap: azar en las FILAS (visitas)", 24, color=NARANJA).next_to(g1, DOWN, buff=0.3)
        tg2 = T("max_features: azar en las COLUMNAS", 24, color=MORADO).next_to(g2, DOWN, buff=0.3)
        with self.voz("Resumen de los dos trucos. El bootstrap mete azar en las filas: qué visitas ve cada árbol."):
            self.play(FadeIn(g1), FadeIn(tg1))
            self.play(*[g1[r * 6 + cc].animate.set_fill(NARANJA, 0.8) for r in (0, 2, 3) for cc in range(6)])
        with self.voz("Y la selección aleatoria de variables mete azar en las columnas: qué pistas puede usar en cada corte. Diversidad en las observaciones, y diversidad en las características."):
            self.play(FadeIn(g2), FadeIn(tg2))
            self.play(*[g2[r * 6 + cc].animate.set_fill(MORADO, 0.8) for r in range(6) for cc in (1, 4)])
        self.limpiar()

        # votación y promedio
        tit_v = T("Clasificación: votación", 30, color=VERDE, weight=BOLD).move_to(LEFT * 3.4 + UP * 2.4)
        tit_p = T("Regresión: promedio", 30, color=AZUL, weight=BOLD).move_to(RIGHT * 3.4 + UP * 2.4)
        votos = ["A", "B", "A", "A"]
        filas_v = VGroup(*[VGroup(E("🌳", 40), T(f"Árbol {i+1}  →  Clase {v}", 24, color=VERDE if v == "A" else ROJO)).arrange(RIGHT, buff=0.25)
                           for i, v in enumerate(votos)]).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tit_v, DOWN, buff=0.35)
        precios = ["185.000 €", "192.000 €", "178.000 €", "189.000 €"]
        filas_p = VGroup(*[VGroup(E("🌳", 40), T(f"Árbol {i+1}  →  {p}", 24)).arrange(RIGHT, buff=0.25)
                           for i, p in enumerate(precios)]).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tit_p, DOWN, buff=0.35)
        sep = DashedLine(UP * 2.7, DOWN * 2.3, color=GRIS)
        with self.voz("Ahora cada árbol da su respuesta y hay que juntarlas. Los dos ejemplos de la diapositiva. En clasificación, cada árbol vota. Clase A puede ser compra, y clase B no compra."):
            self.play(Write(tit_v), Create(sep))
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas_v], lag_ratio=0.3), run_time=2)
        rv = T("Resultado: Clase A (3 votos)", 26, color=VERDE).next_to(filas_v, DOWN, buff=0.35)
        with self.voz("Tres árboles dicen A y uno dice B. Gana la mayoría: clase A, con tres votos. Aunque un árbol se equivoque, el grupo acierta."):
            self.play(*[Indicate(filas_v[i], color=VERDE) for i in (0, 2, 3)])
            self.play(Write(rv))
        with self.voz("En regresión no se vota, se hace la media. Cuatro árboles dicen cuatro precios para una casa."):
            self.play(Write(tit_p))
            self.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.2) for f in filas_p], lag_ratio=0.3), run_time=2)
        cuenta = VGroup(T("185 + 192 + 178 + 189 = 744", 22), T("744 ÷ 4 = 186  →  186.000 €", 26, color=AZUL)).arrange(DOWN, buff=0.12).next_to(filas_p, DOWN, buff=0.3)
        with self.voz("Sumamos: ciento ochenta y cinco más ciento noventa y dos más ciento setenta y ocho más ciento ochenta y nueve, setecientos cuarenta y cuatro. Entre cuatro: ciento ochenta y seis mil euros."):
            self.play(Write(cuenta[0]))
            self.play(Write(cuenta[1]))
        self.limpiar()

        # por qué funciona
        diana = VGroup(*[Circle(radius=r, color=c, stroke_width=4) for r, c in [(2.0, GRIS), (1.4, GRIS), (0.8, GRIS)]], Dot(radius=0.1, color=AMARILLO)).shift(LEFT * 3.2 + DOWN * 0.1)
        offs = [(-1.1, 0.7), (0.9, 1.0), (1.2, -0.6), (-0.8, -1.0), (0.3, 1.4), (-1.3, -0.2), (0.9, -1.3), (-0.2, 0.1 - 0.0)]
        tiros = VGroup(*[Dot(diana.get_center() + np.array([x, y, 0]) * 0.95, radius=0.09, color=AZUL) for x, y in offs[:-1]])
        with self.voz("¿Por qué funciona? Piensa en una diana. El centro es la respuesta correcta. Cada árbol es un tiro: todos fallan un poco, pero cada uno hacia un lado distinto. Sus puntos débiles no coinciden."):
            self.play(Create(diana))
            self.play(LaggedStart(*[FadeIn(t, scale=2) for t in tiros], lag_ratio=0.2), run_time=2)
        mc = np.mean([t.get_center() for t in tiros], axis=0)
        med = Dot(mc, radius=0.14, color=VERDE)
        with self.voz("Si juntas todos los tiros y haces la media, cae casi en el centro. Los errores se compensan y se anulan entre ellos."):
            self.play(*[t.animate.move_to(mc).set_opacity(0.3) for t in tiros], run_time=1.5)
            self.play(FadeIn(med, scale=2))
        razones = VGroup(T("✔ Cada árbol falla en sitios distintos", 23),
                         T("✔ Los errores se compensan", 23),
                         T("✔ Reduce la varianza: más estable", 23),
                         T("✔ Generaliza mejor con datos nuevos", 23),
                         T("✘ Menos interpretable", 23, color=ROJO)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(RIGHT * 3.0 + UP * 0.2)
        with self.voz("Las razones de la diapositiva: errores distintos que se compensan. El conjunto es más estable, y suele acertar mejor con datos nuevos, con menos sobreajuste."):
            self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in razones[:4]], lag_ratio=0.4), run_time=3)
        with self.voz("El precio a pagar: ya no puedes seguir un único camino de preguntas. Son cientos de árboles: es menos interpretable."):
            self.play(FadeIn(razones[4], shift=LEFT * 0.2))
        self.limpiar()
        fv = self.ficha("Varianza", "Cuánto cambia la respuesta del modelo si cambias un poco los datos. Mucha varianza = modelo nervioso, inestable.", "🎢", MORADO).shift(UP * 1.4)
        fgz = self.ficha("Generalizar", "Acertar con datos nuevos, no solo con los que ya ha visto. Es lo que de verdad importa.", "🌍", VERDE).shift(DOWN * 1.4)
        with self.voz("Dos palabras. Varianza: cuánto cambia la respuesta del modelo si cambias un poco los datos. Un árbol solo tiene mucha varianza, como una persona que cambia de opinión con cualquier cosa. El bosque la reduce."):
            self.play(FadeIn(fv, shift=UP))
        with self.voz("Y generalizar: acertar con datos nuevos, no solo con los que ya ha estudiado."):
            self.play(FadeIn(fgz, shift=UP))
        self.limpiar()

        # ================= 9. RF EN LA PRÁCTICA =================
        self.seccion(9, "Random Forest en la práctica")
        hp2 = VGroup(
            VGroup(C("n_estimators", 26), T("cuántos árboles tiene el bosque", 24)),
            VGroup(C("max_depth", 26), T("profundidad máxima de cada árbol", 24)),
            VGroup(C("max_features", 26), T("variables que puede mirar en cada corte", 24)),
            VGroup(C("min_samples_leaf", 26), T("visitas mínimas en cada hoja", 24)),
            VGroup(C("bootstrap", 26), T("True: muestreo con reemplazo (lo normal)", 24)),
            VGroup(C("class_weight", 26), T("peso de cada clase (datos desbalanceados)", 24)),
        ).arrange(DOWN, buff=0.36).shift(UP * 0.2)
        for f in hp2:
            f[0].set_x(-6.0 + f[0].width / 2).set_y(f.get_y())
            f[1].set_x(-1.4 + f[1].width / 2).set_y(f.get_y())
        textos2 = [
            "Los hiperparámetros del bosque. N estimators: el número de árboles. Más árboles suelen ir mejor, pero hasta un límite: llega un punto en que ya no mejora y solo tarda más.",
            "Max depth y min samples leaf ya los conoces: controlan lo grande que es cada árbol.",
            "Max features: cuántas variables al azar en cada corte. Controla lo distintos que son los árboles entre sí.",
            None,
            "Bootstrap igual a True: usar el muestreo con reemplazo. Es lo normal.",
            "Y class weight, muy importante en tu práctica. Solo compra el quince por ciento: los datos están desbalanceados. Con class weight igual a balanced, equivocarse con un comprador cuenta más, y el modelo no los ignora.",
        ]
        for i, tx in enumerate(textos2):
            if tx is None:
                continue
            with self.voz(tx):
                if i == 1:
                    self.play(FadeIn(hp2[1], shift=RIGHT * 0.3), FadeIn(hp2[3], shift=RIGHT * 0.3))
                else:
                    self.play(FadeIn(hp2[i], shift=RIGHT * 0.3))
        self.limpiar()
        axn = Axes(x_range=[0, 400, 100], y_range=[0.80, 0.92, 0.04], x_length=7, y_length=3.6, tips=False,
                   axis_config={"color": GRIS}).shift(DOWN * 0.1)
        curva_n = axn.plot(lambda n: 0.90 - 0.07 * np.exp(-n / 25), x_range=[1, 400], color=VERDE, stroke_width=5)
        lxn = T("número de árboles (n_estimators) →", 22, color=GRIS).next_to(axn, DOWN, buff=0.15)
        lyn = T("acierto", 22, color=GRIS).rotate(PI / 2).next_to(axn, LEFT, buff=0.1)
        meseta = T("a partir de aquí, casi igual", 22, color=AMARILLO).next_to(axn.c2p(250, 0.90), UP, buff=0.15)
        with self.voz("Esto también lo prueba el notebook: bosques de uno, cinco, diez, cien, cuatrocientos árboles. Al principio la nota sube rápido, y luego se queda plana. Por eso no hace falta poner un millón de árboles."):
            self.play(Create(axn), FadeIn(lxn), FadeIn(lyn))
            self.play(Create(curva_n), run_time=2)
            self.play(FadeIn(meseta))
        self.limpiar()
        lineas = [
            "from sklearn.ensemble import RandomForestClassifier",
            "",
            "rf = RandomForestClassifier(n_estimators=300,",
            "                            max_depth=10,",
            "                            class_weight='balanced',",
            "                            random_state=42, n_jobs=-1)",
            "rf.fit(X_train, y_train)",
            "rf.feature_importances_",
        ]
        c = codigo(lineas, 24).shift(UP * 0.5)
        fl_c = c[1]
        self.play(FadeIn(c))
        expl = [([2, 3], "En código: trescientos árboles, cada uno con diez pisos como mucho."),
                ([4], "Class weight balanced, por el desbalance de los compradores."),
                ([5], "Y n jobs menos uno significa: usa todos los núcleos del ordenador, para entrenar los árboles a la vez."),
                ([7], "Y al final, feature importances: la importancia de cada variable. Vamos a verla.")]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[fl_c[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()

        # importancia
        imp = [("PageValues", 0.38), ("ExitRates", 0.10), ("ProductRelated_Duration", 0.09), ("ProductRelated", 0.08), ("BounceRates", 0.06), ("Month", 0.04)]
        barras = VGroup()
        for i, (n, v) in enumerate(imp):
            lab = C(n, 21, WHITE)
            b = Rectangle(width=v * 15, height=0.4, fill_color=AMARILLO if i == 0 else AZUL, fill_opacity=0.9, stroke_width=0)
            fila = VGroup(lab, b)
            lab.move_to(LEFT * 1.3 + DOWN * i * 0.62, aligned_edge=RIGHT)
            b.next_to(lab, RIGHT, buff=0.25)
            barras.add(fila)
        barras.move_to(UP * 0.4)
        with self.voz("Random Forest puede estimar qué variables le han ayudado más a predecir. Cada vez que una variable se usa en un corte y baja la impureza, suma puntos. Se suman en todos los árboles y sale este gráfico."):
            self.play(LaggedStart(*[FadeIn(b[0]) for b in barras], lag_ratio=0.1))
            self.play(LaggedStart(*[GrowFromEdge(b[1], LEFT) for b in barras], lag_ratio=0.2), run_time=3)
        with self.voz("En tu práctica gana PageValues, con muchísima diferencia. Luego la tasa de salida y el tiempo mirando productos."):
            self.play(Indicate(barras[0], color=AMARILLO))
        self.limpiar()
        paraguas = E("☂️", 100).shift(LEFT * 3 + UP * 0.8)
        lluvia = E("🌧️", 100).shift(RIGHT * 3 + UP * 0.8)
        flc = Arrow(paraguas.get_right(), lluvia.get_left(), buff=0.3, color=GRIS)
        tache = Cross(flc, stroke_color=ROJO, stroke_width=6).scale(0.5)
        tt = T("¿Causa?", 26, color=GRIS).next_to(flc, UP, buff=0.1)
        with self.voz("Tres avisos de la diapositiva. Uno: importancia no implica causalidad. Si ves mucha gente con paraguas, adivinas que llueve. Pero los paraguas no provocan la lluvia."):
            self.play(FadeIn(paraguas), FadeIn(lluvia))
            self.play(GrowArrow(flc), FadeIn(tt))
            self.play(Create(tache))
        fc = T("PageValues ayuda a PREDECIR la compra, no demuestra que la PROVOQUE", 24, color=AMARILLO).shift(DOWN * 1.3)
        with self.voz("Igual aquí: PageValues va de la mano de la compra y ayuda a predecirla, pero eso no demuestra que la cause."):
            self.play(Write(fc))
        self.limpiar()
        b_a = VGroup(C("ProductRelated", 22, WHITE), Rectangle(width=2.4, height=0.4, fill_color=AZUL, fill_opacity=0.9, stroke_width=0)).arrange(RIGHT, buff=0.25)
        b_b = VGroup(C("ProductRelated_Duration", 22, WHITE), Rectangle(width=2.6, height=0.4, fill_color=AZUL, fill_opacity=0.9, stroke_width=0)).arrange(RIGHT, buff=0.25)
        bb = VGroup(b_a, b_b).arrange(DOWN, aligned_edge=RIGHT, buff=0.3).shift(UP * 1.2)
        with self.voz("Dos: si dos variables están correlacionadas, es decir, van juntas, se reparten la importancia. Cuántas páginas de producto ves y cuántos minutos pasas en ellas van muy de la mano. Cada una sale a medias, aunque juntas pesan mucho."):
            self.play(FadeIn(bb))
            self.play(b_a[1].animate.stretch_to_fit_width(1.2, about_edge=LEFT), b_b[1].animate.stretch_to_fit_width(1.4, about_edge=LEFT))
        tres = T("Tres: es orientativa. Una pista, no una prueba estadística.", 26, color=AMARILLO).shift(DOWN * 0.9)
        with self.voz("Y tres: interprétala con precaución. Es una herramienta orientativa, no una prueba rigurosa."):
            self.play(Write(tres))
        self.limpiar()

        # árbol vs RF
        filas_t = [("Aspecto", "Árbol de decisión", "Random Forest"),
                   ("Interpretabilidad", "alta: se dibuja", "media-baja"),
                   ("Estabilidad", "baja", "alta"),
                   ("Sobreajuste", "alto sin control", "menor"),
                   ("Velocidad", "muy alta", "menor"),
                   ("Precisión habitual", "moderada", "alta"),
                   ("Nº de modelos", "uno", "muchos (100 por defecto)")]
        tb = tabla(filas_t, [-4.2, -0.2, 3.9], size=24, dy=0.6).move_to(UP * 0.6)
        for i in (1, 4):
            tb[i][1].set_color(VERDE); tb[i][2].set_color(ROJO)
        for i in (2, 3, 5):
            tb[i][1].set_color(ROJO); tb[i][2].set_color(VERDE)
        with self.voz("La comparación de la diapositiva treinta y seis. El árbol se entiende muy bien y es rapidísimo. Pero es poco estable y sobreajusta si no lo controlas."):
            self.play(FadeIn(tb[0]))
            self.play(LaggedStart(*[FadeIn(f) for f in tb[1:5]], lag_ratio=0.3), run_time=2.5)
        with self.voz("El bosque suele acertar más y es estable, pero son muchos modelos, por defecto cien árboles, así que es más lento y cuesta más explicarlo."):
            self.play(LaggedStart(*[FadeIn(f) for f in tb[5:]], lag_ratio=0.3), run_time=1.5)
        fr = T("El árbol explica mejor; Random Forest suele predecir mejor.", 28, color=AMARILLO).to_edge(DOWN, buff=1.25)
        with self.voz("La frase para recordar: el árbol explica mejor, y Random Forest suele predecir mejor. Elige según si te importa más poder explicarlo."):
            self.play(Write(fr))
        self.limpiar()

        # ================= 10. BOOSTING =================
        self.seccion(10, "Gradient Boosting y XGBoost")
        self.decir("Último bloque. Random Forest entrena muchos árboles a la vez, cada uno por su cuenta. Gradient Boosting hace algo diferente: los árboles trabajan en cadena, y cada uno corrige los errores del anterior.")
        golf = E("⛳", 90).shift(RIGHT * 4.5 + UP * 0.6)
        bola_g = Dot(LEFT * 5 + UP * 0.2, radius=0.14, color=WHITE)
        g_txt = VGroup(T("1º golpe: se queda corto", 22), T("2º: corrige lo que faltaba", 22), T("3º: ajusta el último trocito", 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(LEFT * 1.5 + DOWN * 1.4)
        with self.voz("Piensa en el golf. El primer golpe te deja lejos del hoyo. El segundo no empieza de cero: corrige lo que faltaba. Y el tercero ajusta el último trocito."):
            self.play(FadeIn(golf), FadeIn(bola_g))
            self.play(bola_g.animate.move_to(RIGHT * 1.6 + UP * 0.2), FadeIn(g_txt[0]), run_time=1)
            self.play(bola_g.animate.move_to(RIGHT * 3.6 + UP * 0.2), FadeIn(g_txt[1]), run_time=0.8)
            self.play(bola_g.animate.move_to(golf.get_bottom() + UP * 0.1 + LEFT * 0.15), FadeIn(g_txt[2]), run_time=0.6)
        self.limpiar()

        # cadena con números
        axb = Axes(x_range=[0, 4, 1], y_range=[0, 320, 100], x_length=6, y_length=4.0, tips=False,
                   axis_config={"color": GRIS, "include_ticks": False}).shift(LEFT * 2.6 + DOWN * 0.2)
        objetivo = DashedLine(axb.c2p(0, 300), axb.c2p(4, 300), color=AMARILLO)
        to = T("precio real: 300", 22, color=AMARILLO).next_to(objetivo, UP, buff=0.05).align_to(objetivo, LEFT)
        ancho = 1.0

        def barra(i, desde, hasta, color):
            p0, p1 = axb.c2p(i + 0.5, desde), axb.c2p(i + 0.5, hasta)
            return Rectangle(width=ancho, height=abs(p1[1] - p0[1]), fill_color=color, fill_opacity=0.85, stroke_width=0).move_to((p0 + p1) / 2)

        b1 = barra(0, 0, 250, AZUL)
        with self.voz("Lo vemos con números. Queremos predecir el precio de una casa que vale trescientos mil euros. El modelo uno, un árbol sencillo, dice doscientos cincuenta. Le faltan cincuenta: ese es su error, el residuo."):
            self.play(Create(axb), Create(objetivo), FadeIn(to))
            self.play(GrowFromEdge(b1, DOWN))
        e1 = T("Modelo 1: 250  (error: falta 50)", 24, color=AZUL).move_to(RIGHT * 3.6 + UP * 1.6)
        self.play(FadeIn(e1))
        b2a, b2b = barra(1, 0, 250, AZUL), barra(1, 250, 290, VERDE)
        e2 = T("Modelo 2 aprende el error: +40 → 290", 24, color=VERDE).move_to(RIGHT * 3.6 + UP * 0.8)
        with self.voz("El modelo dos no intenta adivinar el precio: intenta adivinar ese error de cincuenta. Dice cuarenta. Sumados: doscientos noventa. Ya solo faltan diez."):
            self.play(TransformFromCopy(b1, b2a))
            self.play(GrowFromEdge(b2b, DOWN), FadeIn(e2))
        b3a, b3b, b3c = barra(2, 0, 250, AZUL), barra(2, 250, 290, VERDE), barra(2, 290, 298, NARANJA)
        e3 = T("Modelo 3 ajusta lo que queda: +8 → 298", 24, color=NARANJA).move_to(RIGHT * 3.6)
        with self.voz("El modelo tres aprende lo que todavía falla: suma ocho. Doscientos noventa y ocho. Casi perfecto."):
            self.play(TransformFromCopy(VGroup(b2a, b2b), VGroup(b3a, b3b)))
            self.play(GrowFromEdge(b3c, DOWN), FadeIn(e3))
        fin_b = T("Predicción final = suma de todos", 26, color=AMARILLO).move_to(RIGHT * 3.6 + DOWN * 1.0)
        with self.voz("La predicción final es la suma de todos los modelos. Cada árbol nuevo se construye para corregir los errores del conjunto anterior, y el error residual va bajando poco a poco. Es muy potente con datos en tabla, como los de tu práctica."):
            self.play(Write(fin_b))
        self.limpiar()
        fres = self.ficha("Residuo (error residual)", "Lo que le falta a la predicción para llegar al valor real. Real 300, predice 250: residuo 50.", "📐", AZUL).shift(UP * 1.4)
        fbo = self.ficha("Boosting", "Modelos en cadena: cada uno se fija en lo que el anterior aún hace mal. Lo contrario del bosque, que va en paralelo.", "🔗", NARANJA).shift(DOWN * 1.4)
        with self.voz("Dos palabras. Residuo: lo que le falta a la predicción para llegar al valor real."):
            self.play(FadeIn(fres, shift=UP))
        with self.voz("Y boosting, que significa impulsar: modelos en cadena, donde cada uno se fija en lo que el anterior todavía hace mal."):
            self.play(FadeIn(fbo, shift=UP))
        self.limpiar()

        # XGBoost
        xg = VGroup(E("🚀", 90), VGroup(T("XGBoost", 44, color=NARANJA, weight=BOLD), T("eXtreme Gradient Boosting", 26, color=GRIS)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)).arrange(RIGHT, buff=0.4).shift(UP * 2.0)
        with self.voz("Y XGBoost, que significa gradient boosting extremo. Es la misma idea de la cadena, pero programada para ser muy rápida, eficiente y aguantar datos enormes."):
            self.play(FadeIn(xg, shift=DOWN * 0.3))
        xl3 = self.lista([("🔗", "Corrección secuencial: cada árbol predice los errores de todos los anteriores"),
                          ("⛰️", "Calcula el error con gradientes: la pendiente y la curvatura"),
                          ("🎯", "Aprende de sus errores poco a poco: más precisión y robustez")], size=23, buff=0.4).shift(DOWN * 0.6)
        with self.voz("Tres ideas de la diapositiva. Uno: corrección secuencial. Cada árbol nuevo se entrena para predecir los errores de todos los árboles anteriores juntos."):
            self.play(FadeIn(xl3[0], shift=RIGHT * 0.3))
        with self.voz("Dos: no usa los errores tal cual. Usa gradientes de primer y segundo orden. Dicho fácil: no solo mira hacia dónde baja la cuesta del error, la pendiente, sino también cómo de curva es. Así da pasos más acertados y llega antes."):
            self.play(FadeIn(xl3[1], shift=RIGHT * 0.3))
        with self.voz("Y tres: repitiendo esto muchas veces, aprende de sus errores y gana mucha precisión."):
            self.play(FadeIn(xl3[2], shift=RIGHT * 0.3))
        self.limpiar()
        lineas = [
            "from xgboost import XGBClassifier",
            "",
            "xgb = XGBClassifier(n_estimators=300,",
            "                    learning_rate=0.05,",
            "                    max_depth=3,",
            "                    early_stopping_rounds=30)",
        ]
        c = codigo(lineas, 25).shift(UP * 0.8)
        fl_c = c[1]
        self.play(FadeIn(c))
        expl = [([2], "En el notebook verás este código. N estimators: cuántos árboles en la cadena, como mucho."),
                ([3], "Learning rate, tasa de aprendizaje: qué parte de su corrección suma cada árbol. Con cero coma cero cinco, cada árbol corrige solo un poquito, con prudencia. Por eso hacen falta más árboles."),
                ([4], "Max depth tres: aquí se usan árboles pequeños, de pocos pisos. Cada uno aporta poquito, pero la cadena entera es muy fuerte."),
                ([5], "Y early stopping, parar pronto: si en treinta árboles seguidos la nota de validación no mejora, se detiene. Así no sigue añadiendo árboles que solo memorizan.")]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[fl_c[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()

        # XGBoost vs RF
        rf_lado = VGroup()
        arbs = VGroup(*[E("🌳", 50) for _ in range(4)]).arrange(DOWN, buff=0.15).shift(LEFT * 5.2 + UP * 0.6)
        voto = VGroup(E("🗳️", 50)).shift(LEFT * 3.0 + UP * 0.6)
        flr = VGroup(*[Arrow(a.get_right(), voto.get_left(), buff=0.1, stroke_width=2, color=GRIS, max_tip_length_to_length_ratio=0.12) for a in arbs])
        rf_lado.add(arbs, voto, flr)
        trf = T("Random Forest: en paralelo", 28, color=VERDE, weight=BOLD).next_to(VGroup(arbs, voto), UP, buff=0.3)
        cad = VGroup(*[E("🌳", 50) for _ in range(4)]).arrange(RIGHT, buff=0.6).shift(RIGHT * 3.2 + UP * 0.6)
        flx = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, stroke_width=3, color=NARANJA) for a, b in zip(cad[:-1], cad[1:])])
        txg = T("XGBoost: en cadena", 28, color=NARANJA, weight=BOLD).next_to(cad, UP, buff=0.3).match_y(trf)
        with self.voz("Y la última diapositiva: XGBoost contra Random Forest. En Random Forest los árboles trabajan en paralelo, cada uno por su lado, y al final votan."):
            self.play(Write(trf))
            self.play(LaggedStart(*[GrowFromEdge(a, DOWN) for a in arbs], lag_ratio=0.05), run_time=0.8)
            self.play(FadeIn(voto), *[GrowArrow(f) for f in flr])
        with self.voz("En XGBoost van en fila: el segundo espera al primero, porque necesita saber sus errores."):
            self.play(Write(txg))
            for k in range(4):
                anims = [GrowFromEdge(cad[k], DOWN)]
                if k > 0:
                    anims.append(GrowArrow(flx[k - 1]))
                self.play(*anims, run_time=0.5)
        lrf = VGroup(*[T(t, 21) for t in ["Cada árbol, independiente", "Reduce sobre todo la varianza", "Necesita poco ajuste", "Más robusto por defecto"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        lxg = VGroup(*[T(t, 21) for t in ["Cada árbol corrige al anterior", "Muy potente con datos en tabla", "Necesita más ajuste", "Puede sobreajustar sin control"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        lrf.next_to(VGroup(arbs, voto), DOWN, buff=0.4).align_to(arbs, LEFT)
        lxg.next_to(cad, DOWN, buff=0.4).align_to(cad, LEFT)
        with self.voz("Random Forest reduce sobre todo la varianza, necesita poco ajuste y funciona bien a la primera. Es más robusto por defecto."):
            self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.2) for t in lrf], lag_ratio=0.3), run_time=2)
        with self.voz("XGBoost suele ser todavía más potente con datos en tabla, pero hay que ajustar más hiperparámetros, y si no lo controlas, puede sobreajustar."):
            self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.2) for t in lxg], lag_ratio=0.3), run_time=2)
        self.limpiar()
        fbb = VGroup(T("Bagging  →  Random Forest", 32, color=VERDE), T("entrenar modelos diversos a la vez y juntarlos", 24, color=GRIS),
                     T("Boosting  →  XGBoost", 32, color=NARANJA), T("construir modelos en cadena que mejoran el conjunto", 24, color=GRIS)).arrange(DOWN, buff=0.2)
        fbb[2].shift(DOWN * 0.3); fbb[3].shift(DOWN * 0.3)
        with self.voz("Como resume el notebook: Random Forest es bagging, modelos diversos entrenados a la vez y juntados. XGBoost es boosting, modelos en cadena que mejoran el conjunto. No es un Random Forest más potente: es otra estrategia."):
            self.play(FadeIn(fbb[:2], shift=UP * 0.2))
            self.play(FadeIn(fbb[2:], shift=UP * 0.2))
        self.decir("Y no hay un ganador universal. El mejor modelo depende de tus datos, de qué errores te cuestan más y de si necesitas explicarlo. A veces un árbol sencillo es suficiente.")
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "Árbol = preguntas «¿variable ≤ umbral?» hasta una hoja con la predicción",
            "Raíz, nodo de decisión, rama y hoja. Cortes rectos, perpendiculares a los ejes",
            "Gini = 1 − Σp²: 0 = puro, 0,5 = mitad y mitad. Se elige el corte que más lo baja",
            "Crece greedy; se controla con max_depth, min_samples_*, ccp_alpha y validación",
            "Muy profundo = overfitting. En regresión predice escalones (media de la hoja)",
            "Random Forest = bootstrap + variables al azar + votación o media",
            "Importancia de variables ≠ causalidad. class_weight para datos desbalanceados",
            "Boosting: modelos en cadena que corrigen el error. XGBoost = boosting optimizado",
            "Bosque en paralelo (robusto) vs XGBoost en cadena (potente, más ajuste)",
        ])
        with self.voz("Resumen. Un árbol hace preguntas sobre umbrales hasta llegar a una hoja. Tiene raíz, nodos de decisión, ramas y hojas, y corta el espacio con líneas rectas."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:2]], lag_ratio=0.4))
        with self.voz("Elige cada pregunta con el Gini, creciendo de forma greedy, y se frena con los hiperparámetros y la poda para no memorizar."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[2:5]], lag_ratio=0.4))
        with self.voz("Random Forest junta muchos árboles distintos, gracias al bootstrap y a las variables al azar, y vota. La importancia de variables orienta, pero no demuestra causas."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[5:7]], lag_ratio=0.4))
        with self.voz("Y el boosting pone los árboles en cadena para corregir errores. XGBoost es su versión optimizada: muy potente, pero hay que ajustarlo."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[7:]], lag_ratio=0.4))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("🌳", 120), T("¡Ya sabes árboles, bosques y boosting!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Con esto entiendes las diapositivas diecinueve a treinta y nueve y lo que hiciste en la práctica de la tienda. Si algo no ha quedado claro, vuelve a esa parte. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
