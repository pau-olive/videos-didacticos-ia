from base import *
import random


def codigo(lineas, size=24):
    filas = VGroup(*[Text(l if l else " ", font=MONO, font_size=size, color="#e2e8f0") for l in lineas])
    filas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    caja = RoundedRectangle(corner_radius=0.2, width=filas.width + 0.6, height=filas.height + 0.5,
                            fill_color="#020617", fill_opacity=1, stroke_color=GRIS, stroke_width=1.5).move_to(filas)
    return VGroup(caja, filas)


def marca(fila, color=AMARILLO):
    return SurroundingRectangle(fila, color=color, buff=0.08, stroke_width=3)


def nodo(texto, color=AZUL, size=22, hoja=False):
    """Caja del árbol: pregunta (nodo) o respuesta final (hoja)."""
    t = VGroup(*[T(l, size, color=WHITE) for l in texto.split("\n")]).arrange(DOWN, buff=0.06)
    caja = RoundedRectangle(corner_radius=0.5 if hoja else 0.15, width=t.width + 0.4, height=t.height + 0.3,
                            stroke_color=color, stroke_width=3,
                            fill_color=color if hoja else "#1e293b", fill_opacity=0.35 if hoja else 1)
    caja.move_to(t)
    return VGroup(caja, t)


def rama(a, b, txt, color=GRIS):
    fl = Arrow(a.get_bottom(), b.get_top(), buff=0.05, stroke_width=3, color=color, max_tip_length_to_length_ratio=0.15)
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


class Video(Clase):
    def construct(self):
        random.seed(3)
        # ---------------- PORTADA ----------------
        self.portada("MP3 · Programació d'IA  ·  Vídeo de repaso", "Árboles de decisión y Random Forest", "🌳")
        self.decir("Hola Pau. En este vídeo vamos a entender los árboles de decisión y el Random Forest, que es un bosque de árboles. Todo desde cero y con palabras muy fáciles.")
        self.decir("Es la práctica de la tienda online: adivinar si una visita a la web acaba en compra o no. Vamos a ir paso a paso.")
        self.limpiar()

        mapa = self.lista([
            ("🌳", "1. El árbol: un juego de preguntas sí o no"),
            ("🎱", "2. Cómo elige la pregunta: pureza y Gini"),
            ("✂️", "3. El árbol que memoriza y cómo podarlo"),
            ("🌲", "4. Random Forest: muchos árboles que votan"),
            ("📊", "5. Qué variables importan más"),
            ("⚖️", "6. Cuando acertar mucho no significa nada"),
            ("🎣", "7. Precision, recall, F1 y ROC-AUC"),
            ("🔁", "8. Validación cruzada y GridSearch"),
        ], size=27, buff=0.24)
        with self.voz("Este es el plan. Ocho pasos, de lo más fácil a lo más difícil. Vamos uno por uno."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.15), run_time=3)
        self.limpiar()

        # ---------------- 1. EL ÁRBOL ----------------
        self.seccion(1, "El árbol: un juego de preguntas sí o no")
        pers = VGroup(*[E(e, 70) for e in ["👩", "👨", "👱", "👴", "👧", "🧔"]]).arrange_in_grid(2, 3, buff=0.45).shift(LEFT * 3.5 + DOWN * 0.1)
        with self.voz("¿Conoces el juego de ¿Quién es quién? Tienes muchas caras y vas haciendo preguntas de sí o no para descartar: ¿tiene gafas? ¿Tiene barba?"):
            self.play(LaggedStart(*[FadeIn(p, scale=0.6) for p in pers], lag_ratio=0.15), run_time=2)
        p1 = T("¿Es un hombre?  →  sí", 28, color=AMARILLO).shift(RIGHT * 2.6 + UP * 1.2)
        p2 = T("¿Tiene barba?  →  sí", 28, color=AMARILLO).shift(RIGHT * 2.6 + UP * 0.2)
        res = T("¡Es este!", 32, color=VERDE).shift(RIGHT * 2.6 + DOWN * 0.9)
        with self.voz("Con cada respuesta te quedas con menos candidatos. ¿Es un hombre? Sí. Fuera las mujeres. ¿Tiene barba? Sí. Ya lo tienes."):
            self.play(Write(p1))
            self.play(*[pers[i].animate.set_opacity(0.15) for i in (0, 4)])
            self.play(Write(p2))
            self.play(*[pers[i].animate.set_opacity(0.15) for i in (1, 2, 3)])
            self.play(Write(res), pers[5].animate.scale(1.3))
        self.decir("Un árbol de decisión es exactamente eso: una cadena de preguntas de sí o no que acaba en una respuesta. La gran diferencia es que las preguntas no las inventas tú: el ordenador las descubre solo mirando los datos.")
        self.limpiar()

        # dataset
        tienda = E("🛒", 100).shift(LEFT * 4.5 + UP * 1)
        info = VGroup(T("12.330 visitas a una tienda online", 28),
                      T("Cada visita: páginas vistas, minutos,", 28),
                      T("mes, tipo de visitante...", 28),
                      T("Pregunta: ¿acaba en compra?  (Revenue)", 28, color=AMARILLO)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).shift(RIGHT * 1.2 + UP * 1)
        with self.voz("En la práctica usáis un dataset real que se llama Online Shoppers. Son doce mil trescientas treinta visitas a una tienda por internet."):
            self.play(FadeIn(tienda, scale=0.6), FadeIn(info[0]))
        with self.voz("De cada visita sabemos cosas: cuántas páginas miró, cuántos minutos estuvo, en qué mes fue... Y lo que queremos adivinar es si esa visita acabó comprando o no. Esa columna se llama Revenue."):
            self.play(LaggedStart(*[FadeIn(i, shift=LEFT * 0.3) for i in info[1:]], lag_ratio=0.5), run_time=2.5)
        filas = VGroup()
        cab = ["páginas", "minutos", "mes", "¿compra?"]
        datos = [["3", "2", "May", "No"], ["25", "40", "Nov", "Sí"], ["1", "0", "Mar", "No"]]
        for i, f in enumerate([cab] + datos):
            fila = VGroup(*[T(x, 24, color=(AMARILLO if i == 0 else (VERDE if x == "Sí" else (ROJO if x == "No" and j == 3 else WHITE)))).move_to(RIGHT * j * 2.2)
                            for j, x in enumerate(f)])
            fila.shift(DOWN * i * 0.5)
            filas.add(fila)
        filas.move_to(DOWN * 1.5 + RIGHT * 0.3)
        with self.voz("Es como un Excel: cada fila es una visita y cada columna es un dato de esa visita."):
            self.play(LaggedStart(*[FadeIn(f) for f in filas], lag_ratio=0.3), run_time=2)
        self.limpiar()
        f1 = self.ficha("Variable (feature)", "Cada columna que describe un ejemplo: páginas vistas, minutos, mes... Son las pistas.", "🔎", AZUL).shift(UP * 1.6)
        f2 = self.ficha("Variable objetivo", "La columna que queremos adivinar. Aquí: Revenue, ¿compra sí o no?", "🎯", VERDE).shift(DOWN * 1.3)
        with self.voz("Dos palabras. Variable, o feature en inglés: cada columna que describe la visita. Son las pistas que usa el modelo."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y variable objetivo: la columna que queremos adivinar. Como la respuesta es elegir entre dos cajones, sí o no, a esto se le llama clasificación."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # dibujar el árbol
        raiz = nodo("¿PageValues > 0?", AMARILLO).move_to(UP * 2.3)
        h_no = nodo("No compra", ROJO, hoja=True).move_to(LEFT * 3.5 + UP * 0.4)
        n2 = nodo("¿Más de 8 minutos\nmirando productos?", AMARILLO).move_to(RIGHT * 2.5 + UP * 0.4)
        h_si = nodo("Compra", VERDE, hoja=True).move_to(RIGHT * 4.6 + DOWN * 1.6)
        h_no2 = nodo("No compra", ROJO, hoja=True).move_to(RIGHT * 0.6 + DOWN * 1.6)
        r1 = rama(raiz, h_no, "no")
        r2 = rama(raiz, n2, "sí")
        r3 = rama(n2, h_no2, "no")
        r4 = rama(n2, h_si, "sí")
        with self.voz("Así se ve un árbol entrenado con estos datos. Arriba, la primera pregunta: ¿PageValues es mayor que cero? PageValues mide si la persona ha visto páginas que normalmente llevan a comprar, como el carrito."):
            self.play(FadeIn(raiz, shift=DOWN * 0.3))
        with self.voz("Si la respuesta es no, ya está: casi seguro que no compra. Hemos llegado al final de ese camino."):
            self.play(GrowArrow(r1[0]), FadeIn(r1[1]))
            self.play(FadeIn(h_no, scale=0.7))
        with self.voz("Si es que sí, hacemos otra pregunta: ¿ha estado más de ocho minutos mirando productos? Si sí, compra. Si no, no compra."):
            self.play(GrowArrow(r2[0]), FadeIn(r2[1]), FadeIn(n2, shift=DOWN * 0.3))
            self.play(GrowArrow(r3[0]), FadeIn(r3[1]), FadeIn(h_no2, scale=0.7))
            self.play(GrowArrow(r4[0]), FadeIn(r4[1]), FadeIn(h_si, scale=0.7))
        visita = E("🧑‍💻", 45).next_to(raiz, LEFT, buff=0.3)
        with self.voz("Ahora llega una visita nueva. Ha visto el carrito, así que PageValues es mayor que cero: baja por el sí. Ha estado quince minutos mirando productos: otra vez sí. Resultado: el árbol dice que comprará."):
            self.play(FadeIn(visita))
            self.play(visita.animate.next_to(n2, LEFT, buff=0.2), run_time=1.5)
            self.play(visita.animate.next_to(h_si, LEFT, buff=0.2), run_time=1.5)
            self.play(Indicate(h_si, color=VERDE, scale_factor=1.2))
        self.limpiar()

        arbol_mini = VGroup(nodo("pregunta", AMARILLO, 20).move_to(UP * 1.6 + LEFT * 4.3))
        hh = VGroup(nodo("respuesta", VERDE, 20, hoja=True).move_to(LEFT * 5.4 + DOWN * 0.2),
                    nodo("respuesta", ROJO, 20, hoja=True).move_to(LEFT * 3.2 + DOWN * 0.2))
        rr = VGroup(rama(arbol_mini[0], hh[0], "sí"), rama(arbol_mini[0], hh[1], "no"))
        partes = VGroup(T("Raíz: la primera pregunta, arriba del todo", 26, color=AMARILLO),
                        T("Nodo: cada caja con una pregunta", 26, color=AZUL),
                        T("Rama: cada flecha, un camino (sí o no)", 26, color=GRIS),
                        T("Hoja: el final del camino, la respuesta", 26, color=VERDE)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(RIGHT * 1.9 + UP * 0.6)
        with self.voz("Las partes tienen nombres de árbol, pero el árbol está dibujado al revés, con la raíz arriba. La raíz es la primera pregunta. Cada caja con pregunta es un nodo."):
            self.play(FadeIn(arbol_mini), FadeIn(rr), FadeIn(hh))
            self.play(FadeIn(partes[0], shift=LEFT * 0.3), Indicate(arbol_mini))
            self.play(FadeIn(partes[1], shift=LEFT * 0.3))
        with self.voz("Cada flecha es una rama, un camino. Y las cajas finales, donde ya no hay más preguntas y está la respuesta, son las hojas."):
            self.play(FadeIn(partes[2], shift=LEFT * 0.3), Indicate(rr))
            self.play(FadeIn(partes[3], shift=LEFT * 0.3), Indicate(hh))
        self.decir("Lo mejor de los árboles: se entienden. Puedes leer el camino y explicarle a cualquiera por qué el modelo ha dicho que sí. Eso se llama ser interpretable.")
        self.limpiar()
        fe = self.ficha("¿Y no hay que escalar?", "No. El árbol solo pregunta «¿es mayor que X?». Da igual si son minutos o segundos: el orden no cambia.", "📏", NARANJA)
        with self.voz("Una pregunta del enunciado: ¿por qué el árbol no necesita escalar los datos, o sea, ponerlos todos en la misma escala? Porque solo pregunta si algo es mayor o menor que un número. Da igual medir en minutos o en segundos: quien estuvo más tiempo sigue estando por encima."):
            self.play(FadeIn(fe, shift=UP))
        self.limpiar()

        # ---------------- 2. PUREZA Y GINI ----------------
        self.seccion(2, "Cómo elige la pregunta: pureza y Gini")
        self.decir("Pero, ¿cómo sabe el ordenador qué pregunta hacer primero? Vamos a verlo con bolas de colores. Verde es una visita que compra. Roja, una que no compra.")
        mezcla = caja_bolas(5, 5).shift(LEFT * 3.5 + UP * 0.3)
        pura = caja_bolas(10, 0).shift(RIGHT * 3.5 + UP * 0.3)
        tm = T("mezclado", 30, color=NARANJA).next_to(mezcla, UP)
        tp = T("puro", 30, color=VERDE).next_to(pura, UP)
        with self.voz("Esta caja está muy mezclada: mitad verdes, mitad rojas. Si sacas una bola, no tienes ni idea de qué color saldrá."):
            self.play(FadeIn(mezcla), Write(tm))
        with self.voz("Esta otra es pura: todas verdes. Aquí no hay duda ninguna. Una buena pregunta es la que separa las bolas en cajas lo más puras posible."):
            self.play(FadeIn(pura), Write(tp))
        self.limpiar()
        fg = self.ficha("Impureza de Gini", "Un número que mide cuánto mezclado está un grupo. 0 = todo del mismo color. 0,5 = mitad y mitad (lo peor con 2 colores).", "🎱", MORADO)
        with self.voz("Para medir lo mezclada que está una caja se usa la impureza de Gini. Cero significa pura. Y cero coma cinco, con dos colores, es el máximo desorden, mitad y mitad."):
            self.play(FadeIn(fg, shift=UP))
        self.limpiar()

        formula = T("Gini = 1 − ( p_verde² + p_rojo² )", 36, color=AMARILLO).to_edge(UP, buff=1.0)
        with self.voz("La fórmula es esta. P significa proporción: qué parte de la caja es de cada color. Se elevan al cuadrado, se suman, y se le restan a uno. Vamos a calcularlo."):
            self.play(Write(formula))
        c1 = caja_bolas(5, 5).shift(LEFT * 4.3 + DOWN * 0.3)
        c2 = caja_bolas(10, 0).shift(DOWN * 0.3)
        c3 = caja_bolas(8, 2).shift(RIGHT * 4.3 + DOWN * 0.3)
        k1 = VGroup(T("1 − (0,5² + 0,5²)", 22), T("= 1 − 0,5 = 0,5", 24, color=NARANJA)).arrange(DOWN, buff=0.1).next_to(c1, DOWN, buff=0.25)
        k2 = VGroup(T("1 − (1² + 0²)", 22), T("= 1 − 1 = 0", 24, color=VERDE)).arrange(DOWN, buff=0.1).next_to(c2, DOWN, buff=0.25)
        k3 = VGroup(T("1 − (0,8² + 0,2²)", 22), T("= 1 − 0,68 = 0,32", 24, color=AMARILLO)).arrange(DOWN, buff=0.1).next_to(c3, DOWN, buff=0.25)
        with self.voz("Caja uno: cinco verdes y cinco rojas. Cero coma cinco al cuadrado es cero coma veinticinco. Dos veces, cero coma cinco. Uno menos cero coma cinco: Gini cero coma cinco. Muy mezclada."):
            self.play(FadeIn(c1))
            self.play(Write(k1), run_time=2)
        with self.voz("Caja dos: diez verdes. Proporción de verdes, uno. Uno al cuadrado, uno. Uno menos uno: cero. Pura del todo."):
            self.play(FadeIn(c2))
            self.play(Write(k2), run_time=2)
        with self.voz("Caja tres: ocho verdes y dos rojas. Cero coma ocho al cuadrado, cero coma sesenta y cuatro. Cero coma dos al cuadrado, cero coma cero cuatro. Suman cero coma sesenta y ocho. Gini: cero coma treinta y dos. Bastante limpia."):
            self.play(FadeIn(c3))
            self.play(Write(k3), run_time=2)
        self.limpiar()

        # comparar dos preguntas
        self.decir("Ahora lo importante. Tenemos diez visitas: cuatro compran y seis no. El árbol prueba varias preguntas y se queda con la que deja las cajas más puras.")
        top = caja_bolas(4, 6).shift(UP * 2.1)
        self.play(FadeIn(top))
        izq_t = T("Pregunta A: ¿es fin de semana?", 24, color=AZUL).move_to(LEFT * 3.4 + UP * 0.9)
        der_t = T("Pregunta B: ¿PageValues > 0?", 24, color=AZUL).move_to(RIGHT * 3.4 + UP * 0.9)
        a1, a2 = caja_bolas(2, 3, r=0.13), caja_bolas(2, 3, r=0.13)
        VGroup(a1, a2).arrange(RIGHT, buff=0.4).move_to(LEFT * 3.4 + DOWN * 0.3)
        b1, b2 = caja_bolas(4, 1, r=0.13), caja_bolas(0, 5, r=0.13)
        VGroup(b1, b2).arrange(RIGHT, buff=0.4).move_to(RIGHT * 3.4 + DOWN * 0.3)
        ga = T("Gini 0,48  y  0,48  →  no mejora", 22, color=ROJO).next_to(VGroup(a1, a2), DOWN, buff=0.3)
        gb = T("Gini 0,32  y  0  →  ¡mucho mejor!", 22, color=VERDE).next_to(VGroup(b1, b2), DOWN, buff=0.3)
        with self.voz("Pregunta A: ¿es fin de semana? Separa en dos cajas, pero las dos siguen igual de mezcladas que al principio. Gini cero coma cuarenta y ocho en las dos. No sirve de nada."):
            self.play(Write(izq_t))
            self.play(TransformFromCopy(top, VGroup(a1, a2)), run_time=1.5)
            self.play(Write(ga))
        with self.voz("Pregunta B: ¿PageValues es mayor que cero? Una caja queda casi toda verde, y la otra toda roja, Gini cero. ¡Esta separa muchísimo mejor!"):
            self.play(Write(der_t))
            self.play(TransformFromCopy(top, VGroup(b1, b2)), run_time=1.5)
            self.play(Write(gb))
        with self.voz("Así que el árbol elige la pregunta B. Y luego repite lo mismo dentro de cada caja, una y otra vez, eligiendo siempre la pregunta que más limpia las cajas."):
            self.play(Create(SurroundingRectangle(VGroup(der_t, b1, b2, gb), color=VERDE, buff=0.2)))
        self.limpiar()
        f1 = self.ficha("Entropía", "Otra forma de medir el desorden, muy parecida al Gini. 0 = puro; 1 = mitad y mitad.", "🌀", NARANJA).shift(UP * 1.5)
        f2 = self.ficha("Ganancia de información", "Cuánto baja el desorden al hacer una pregunta. Se elige la pregunta que más gana.", "📈", VERDE).shift(DOWN * 1.4)
        with self.voz("En los apuntes también sale la entropía. Es otra forma de medir el desorden. Funciona casi igual: cero es puro y, con dos colores, uno es mitad y mitad."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y la ganancia de información es cuánto baja el desorden después de hacer una pregunta. La mejor pregunta es la que más gana. Gini o entropía: elige uno, el resultado suele ser casi el mismo."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 3. OVERFITTING ----------------
        self.seccion(3, "El árbol que memoriza y cómo podarlo")
        self.decir("Si dejas al árbol hacer preguntas sin parar, sigue y sigue hasta que cada hoja tiene una sola visita. Mira lo que pasa.")
        # regiones de decisión
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=5, y_length=4.4, tips=False,
                  axis_config={"color": GRIS}).shift(LEFT * 3.2 + DOWN * 0.15)
        xl = T("PageValues", 20, color=GRIS).next_to(ax, DOWN, buff=0.1)
        yl = T("minutos", 20, color=GRIS).rotate(PI / 2).next_to(ax, LEFT, buff=0.1)
        pts = VGroup()
        random.seed(7)
        for _ in range(26):
            x, y = random.uniform(0.3, 9.7), random.uniform(0.3, 9.7)
            compra = (x > 4 and y > 3.5)
            if random.random() < 0.1:
                compra = not compra
            pts.add(Dot(ax.c2p(x, y), radius=0.08, color=VERDE if compra else ROJO))
        pts.add(Dot(ax.c2p(2, 8), radius=0.08, color=VERDE), Dot(ax.c2p(7, 6), radius=0.08, color=ROJO))
        with self.voz("Esto se ve muy bien con un dibujo. Cada punto es una visita. Abajo, PageValues. A la izquierda, minutos. Verdes compran, rojos no. Fíjate que hay algún punto raro, que no sigue la regla: eso es ruido, casualidades."):
            self.play(Create(ax), FadeIn(xl), FadeIn(yl))
            self.play(LaggedStart(*[FadeIn(p, scale=2) for p in pts], lag_ratio=0.05), run_time=2)
        reg_buena = VGroup(
            Rectangle(width=ax.c2p(10, 0)[0] - ax.c2p(4, 0)[0], height=ax.c2p(0, 10)[1] - ax.c2p(0, 3.5)[1],
                      fill_color=VERDE, fill_opacity=0.18, stroke_width=0).move_to(ax.c2p(7, 6.75)),
            DashedLine(ax.c2p(4, 0), ax.c2p(4, 10), color=AMARILLO),
            DashedLine(ax.c2p(4, 3.5), ax.c2p(10, 3.5), color=AMARILLO))
        t_b = T("Árbol sencillo (2 preguntas)", 26, color=VERDE).shift(RIGHT * 3.3 + UP * 2.2)
        t_b2 = VGroup(T("Cada pregunta = un corte recto.", 24), T("Zonas grandes y lógicas.", 24),
                      T("Ignora los puntos raros.", 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(t_b, DOWN, buff=0.3)
        with self.voz("Cada pregunta del árbol es como un corte recto en este dibujo. Un árbol sencillo, con dos preguntas, hace dos cortes: separa una zona verde, la de compra, y lo demás rojo. Ignora los puntos raros. Esto son las regiones de decisión."):
            self.play(Create(reg_buena[1]))
            self.play(Create(reg_buena[2]), FadeIn(reg_buena[0]))
            self.play(Write(t_b), FadeIn(t_b2))
        cortes = VGroup()
        for x0, y0, w, h in [(1.6, 7.2, 0.9, 1.4), (6.4, 5.3, 1.2, 1.3), (8.5, 1.2, 1.2, 1.5), (3.3, 8.6, 0.6, 1.0), (5.0, 2.0, 0.7, 0.9)]:
            cortes.add(Rectangle(width=w * 0.5, height=h * 0.44, stroke_color=AMARILLO, stroke_width=2,
                                 fill_color=NARANJA, fill_opacity=0.3).move_to(ax.c2p(x0, y0)))
        t_m = T("Árbol sin límite (memoriza)", 26, color=ROJO).move_to(t_b)
        t_m2 = VGroup(T("Hace cajitas para cada", 24), T("punto raro. 100% en train,", 24),
                      T("pero falla con visitas nuevas.", 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(t_m, DOWN, buff=0.3)
        with self.voz("Pero un árbol sin límite sigue cortando y cortando, hasta hacer una cajita para cada punto raro. Se lo sabe todo de memoria: acierta el cien por cien en los datos de estudio. Pero con visitas nuevas se equivoca, porque ha aprendido las casualidades."):
            self.play(ReplacementTransform(t_b, t_m), ReplacementTransform(t_b2, t_m2))
            self.play(LaggedStart(*[GrowFromCenter(c) for c in cortes], lag_ratio=0.3), run_time=2.5)
        self.limpiar()

        barras_t = VGroup()
        datos_b = [("Árbol sin límite", 1.00, 0.85), ("Árbol podado", 0.91, 0.90)]
        for i, (n, tr, te) in enumerate(datos_b):
            b1 = Rectangle(width=0.9, height=tr * 3.6, fill_color=AZUL, fill_opacity=0.9, stroke_width=0)
            b2 = Rectangle(width=0.9, height=te * 3.6, fill_color=NARANJA, fill_opacity=0.9, stroke_width=0)
            g = VGroup(b1, b2).arrange(RIGHT, buff=0.15, aligned_edge=DOWN)
            n1 = T(f"{int(tr*100)}%", 22).next_to(b1, UP, buff=0.08)
            n2 = T(f"{int(te*100)}%", 22).next_to(b2, UP, buff=0.08)
            lab = T(n, 24, color=ROJO if i == 0 else VERDE).next_to(g, DOWN, buff=0.2)
            barras_t.add(VGroup(g, n1, n2, lab))
        barras_t.arrange(RIGHT, buff=2.2, aligned_edge=DOWN).shift(LEFT * 1.3 + DOWN * 0.2)
        ley = VGroup(VGroup(Square(0.3, fill_color=AZUL, fill_opacity=1, stroke_width=0), T("train (estudio)", 22)).arrange(RIGHT),
                     VGroup(Square(0.3, fill_color=NARANJA, fill_opacity=1, stroke_width=0), T("test (examen)", 22)).arrange(RIGHT)
                     ).arrange(DOWN, aligned_edge=LEFT).shift(RIGHT * 4.6 + UP * 1)
        with self.voz("Mira las notas. El árbol sin límite saca un cien en los ejercicios que ya ha visto, y bastante menos en el examen. Esa diferencia tan grande es la señal de alarma: overfitting, sobreajuste."):
            self.play(FadeIn(ley))
            self.play(GrowFromEdge(barras_t[0][0], DOWN), FadeIn(barras_t[0][1:]))
        with self.voz("El árbol podado, más pequeño, saca menos en los ejercicios pero más en el examen, y las dos notas se parecen. Ese es el bueno."):
            self.play(GrowFromEdge(barras_t[1][0], DOWN), FadeIn(barras_t[1][1:]))
        self.limpiar()
        fo = self.ficha("Overfitting (sobreajuste)", "Aprender de memoria, hasta las casualidades. Nota altísima en train y mucho peor en test.", "🦜", ROJO).shift(UP * 1.5)
        fu = self.ficha("Underfitting", "Lo contrario: un árbol tan pequeño que no aprende nada. Falla en train Y en test.", "😴", GRIS).shift(DOWN * 1.4)
        with self.voz("Recuerda: overfitting es como un loro que repite de memoria, pero no entiende nada."):
            self.play(FadeIn(fo, shift=UP))
        with self.voz("Y lo contrario, underfitting, es un árbol tan pequeño que no aprende ni lo básico, y falla en todo. Buscamos el punto medio."):
            self.play(FadeIn(fu, shift=UP))
        self.limpiar()

        tij = E("✂️", 90).shift(LEFT * 5 + UP * 1.3)
        with self.voz("¿Cómo se arregla? Podando el árbol, como un jardinero que corta las ramas que sobran. En el código se hace con unos ajustes que eliges tú antes de entrenar. Se llaman hiperparámetros."):
            self.play(FadeIn(tij, scale=0.5))
            self.play(Rotate(tij, angle=0.4), rate_func=there_and_back, run_time=0.8)
        hp = VGroup(
            VGroup(Text("max_depth=4", font=MONO, font_size=28, color=AMARILLO), T("como mucho 4 pisos de preguntas", 26)).arrange(RIGHT, buff=0.4),
            VGroup(Text("min_samples_split=20", font=MONO, font_size=28, color=AMARILLO), T("no partir grupos de menos de 20", 26)).arrange(RIGHT, buff=0.4),
            VGroup(Text("min_samples_leaf=10", font=MONO, font_size=28, color=AMARILLO), T("cada hoja, al menos 10 visitas", 26)).arrange(RIGHT, buff=0.4),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(RIGHT * 0.8 + DOWN * 0.3)
        with self.voz("max depth, profundidad máxima: cuántos pisos de preguntas puede tener como mucho. Con cuatro, el árbol no puede hacer más de cuatro preguntas seguidas."):
            self.play(FadeIn(hp[0], shift=LEFT * 0.3))
        with self.voz("min samples split: no se permite partir un grupo si tiene menos de, por ejemplo, veinte visitas. Y min samples leaf: cada hoja tiene que tener al menos diez visitas. Así no hay hojas de una sola visita rara."):
            self.play(FadeIn(hp[1], shift=LEFT * 0.3))
            self.play(FadeIn(hp[2], shift=LEFT * 0.3))
        self.limpiar()
        fh = self.ficha("Hiperparámetro", "Un ajuste que eliges TÚ antes de entrenar (como la temperatura del horno). Lo que aprende el modelo solo, no lo es.", "🎛️", AMARILLO)
        with self.voz("Hiperparámetro: un ajuste que eliges tú antes de entrenar, como la temperatura del horno antes de meter el pastel. Las preguntas del árbol las aprende él; la profundidad máxima la eliges tú."):
            self.play(FadeIn(fh, shift=UP))
        self.limpiar()

        # ---------------- 4. RANDOM FOREST ----------------
        self.seccion(4, "Random Forest: muchos árboles que votan")
        bote = E("🫙", 110).shift(LEFT * 4.3 + DOWN * 0.1)
        caras = VGroup(*[E(e, 55) for e in ["👩", "👨", "👵", "🧑", "👦", "👱"]]).arrange_in_grid(2, 3, buff=0.6).shift(RIGHT * 0.3 + UP * 0.3)
        nums = ["200", "650", "400", "900", "350", "520"]
        bocad = VGroup(*[T(n, 24, color=AMARILLO).next_to(c, UP, buff=0.1) for n, c in zip(nums, caras)])
        with self.voz("Un árbol solo se equivoca bastante. Pero mira este truco. En una feria hay un bote lleno de caramelos y la gente intenta adivinar cuántos hay."):
            self.play(FadeIn(bote, scale=0.6))
            self.play(LaggedStart(*[FadeIn(c) for c in caras], lag_ratio=0.15))
        media = T("Media: 503   (¡había 500!)", 32, color=VERDE).shift(RIGHT * 0.3 + DOWN * 1.8)
        with self.voz("Cada persona dice un número, y casi todos fallan, unos por arriba y otros por abajo. Pero si haces la media de todos, sale casi exacto. Los errores de unos compensan los de otros. Esto se llama la sabiduría de la multitud."):
            self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bocad], lag_ratio=0.2), run_time=2)
            self.play(Write(media))
        self.decir("Random Forest, que significa bosque aleatorio, hace lo mismo con árboles. Entrena muchos árboles distintos, cada uno da su respuesta, y se hace una votación.")
        self.limpiar()
        fe = self.ficha("Ensemble (conjunto)", "Juntar muchos modelos y combinar sus respuestas. Juntos aciertan más que cada uno solo.", "🤝", VERDE)
        with self.voz("Juntar muchos modelos para que voten se llama ensemble, que significa conjunto. Pero hay un detalle: si todos los árboles fueran iguales, votarían todos lo mismo y no serviría de nada. Tienen que ser diferentes. Para eso hay dos trucos."):
            self.play(FadeIn(fe, shift=UP))
        self.limpiar()

        # bootstrap
        t1 = T("Truco 1: cada árbol estudia con datos distintos (bootstrap)", 28, color=AMARILLO).to_edge(UP, buff=0.9)
        urna = VGroup(E("🗳️", 100)).shift(LEFT * 4.6 + DOWN * 0.3)
        papeletas = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.08, width=0.6, height=0.6, fill_color=WHITE, fill_opacity=0.95, stroke_width=0),
                                    T(str(i + 1), 26, color=BLACK)) for i in range(6)]).arrange(RIGHT, buff=0.15).next_to(urna, UP, buff=0.3)
        with self.voz("Truco uno. Imagina que tus seis visitas son seis papeletas numeradas dentro de una urna."):
            self.play(Write(t1))
            self.play(FadeIn(urna), LaggedStart(*[FadeIn(p) for p in papeletas], lag_ratio=0.1))
        saca = [2, 5, 2, 6, 1, 5]
        sacadas = VGroup()
        for k, n in enumerate(saca):
            p = papeletas[n - 1].copy()
            sacadas.add(p)
        fila_s = sacadas.copy().arrange(RIGHT, buff=0.15).shift(RIGHT * 1.6 + DOWN * 0.1)
        with self.voz("Para el primer árbol sacas una papeleta, apuntas el número, y la vuelves a meter. Y otra vez. Y otra. Seis veces. Como la devuelves, algunas salen repetidas y otras no salen nunca."):
            for k in range(6):
                self.play(TransformFromCopy(papeletas[saca[k] - 1], fila_s[k]), run_time=0.55)
        rep = VGroup(SurroundingRectangle(VGroup(fila_s[0]), color=NARANJA), SurroundingRectangle(fila_s[2], color=NARANJA))
        falta = T("Las papeletas 3 y 4 no han salido", 24, color=GRIS).next_to(fila_s, DOWN, buff=0.4)
        with self.voz("El dos ha salido dos veces, el cinco también, y el tres y el cuatro se han quedado fuera. Así, cada árbol estudia una mezcla distinta de los datos. Sacar con reemplazo así se llama bootstrap."):
            self.play(Create(rep))
            self.play(FadeIn(falta))
        self.limpiar()
        fb = self.ficha("Bootstrap (con reemplazo)", "Sacar ejemplos al azar devolviéndolos cada vez. Unos se repiten y otros se quedan fuera. Cada árbol recibe su propia bolsa.", "🗳️", NARANJA).shift(UP * 1.3)
        fbg = self.ficha("Bagging", "Bootstrap + votación: entrenar cada árbol con su bolsa y luego juntar los votos.", "🎒", AZUL).shift(DOWN * 1.6)
        with self.voz("Recuerda: bootstrap es sacar al azar devolviendo cada vez. Y bagging es el método completo: cada árbol con su bolsa de datos, y luego votación."):
            self.play(FadeIn(fb, shift=UP))
            self.play(FadeIn(fbg, shift=UP))
        self.limpiar()

        t2 = T("Truco 2: cada árbol solo mira algunas columnas", 28, color=AMARILLO).to_edge(UP, buff=0.9)
        colnames = ["páginas", "minutos", "PageValues", "mes", "rebote", "navegador"]
        cols_g = VGroup(*[VGroup(Rectangle(width=1.7, height=2.6, fill_color=AZUL, fill_opacity=0.25, stroke_color=AZUL),
                                 T(c, 20)) for c in colnames]).arrange(RIGHT, buff=0.15).shift(DOWN * 0.2)
        for c in cols_g:
            c[1].move_to(c[0].get_top() + DOWN * 0.3)
        with self.voz("Truco dos. En cada pregunta, el árbol no puede mirar todas las columnas. Solo le dejan ver unas pocas, elegidas al azar."):
            self.play(Write(t2))
            self.play(FadeIn(cols_g))
        with self.voz("Por ejemplo, ahora solo puede elegir entre minutos, mes y navegador. Así, aunque PageValues sea la mejor, a veces no está, y el árbol tiene que buscar otras pistas. Por eso los árboles salen distintos. En el código esto es max features."):
            self.play(*[cols_g[i].animate.set_opacity(0.15) for i in (0, 2, 4)])
            self.play(*[cols_g[i].animate.set_opacity(1) for i in (0, 2, 4)], *[cols_g[i].animate.set_opacity(0.15) for i in (1, 3, 5)])
        self.limpiar()

        # votación
        arboles = VGroup(*[E("🌳", 85) for _ in range(5)]).arrange(RIGHT, buff=0.75).shift(UP * 1.3)
        votos = ["Compra", "No", "Compra", "Compra", "No"]
        vt = VGroup(*[T(v, 24, color=VERDE if v == "Compra" else ROJO).next_to(a, DOWN, buff=0.2) for v, a in zip(votos, arboles)])
        visita = E("🧑‍💻", 60).shift(LEFT * 5.8 + UP * 1.3)
        with self.voz("Ahora llega una visita nueva y se la enseñamos a los cinco árboles del bosque. Cada uno vota."):
            self.play(LaggedStart(*[GrowFromEdge(a, DOWN) for a in arboles], lag_ratio=0.15))
            self.play(LaggedStart(*[FadeIn(v, shift=DOWN * 0.2) for v in vt], lag_ratio=0.25), run_time=2)
        recuento = T("3 votos «Compra»  contra  2 «No»  →  COMPRA", 30, color=VERDE).shift(DOWN * 0.9)
        with self.voz("Tres dicen compra y dos dicen no. Gana la mayoría: el bosque dice que compra. Aunque dos árboles se hayan equivocado, el grupo acierta."):
            self.play(Write(recuento))
            self.play(*[Indicate(vt[i], color=VERDE) for i in (0, 2, 3)])
        self.limpiar()
        lineas = [
            "from sklearn.ensemble import RandomForestClassifier",
            "",
            "rf = RandomForestClassifier(n_estimators=200,",
            "                            max_depth=10,",
            "                            random_state=42)",
            "rf.fit(X_train, y_train)",
            "pred = rf.predict(X_test)",
        ]
        c = codigo(lineas, 24).shift(UP * 0.6)
        fl = c[1]
        self.play(FadeIn(c))
        expl = [
            ([2], "En el código es así. n estimators es el número de árboles del bosque. Aquí, doscientos."),
            ([3], "max depth, igual que antes: cuántos pisos de preguntas puede tener cada árbol."),
            ([4], "Y random state es la semilla del azar. Si pones siempre el mismo número, el azar sale siempre igual y puedes repetir el experimento con el mismo resultado."),
            ([5, 6], "fit entrena, y predict da las respuestas para las visitas del examen. Igual que en el árbol solo, que se llama DecisionTreeClassifier."),
        ]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[fl[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()
        tabla = VGroup()
        filas_t = [("", "Árbol solo", "Random Forest"),
                   ("Se entiende", "✔ mucho", "✘ poco"),
                   ("Memoriza", "✘ fácilmente", "✔ mucho menos"),
                   ("Estable", "✘ cambia mucho", "✔ sí"),
                   ("Rapidez", "✔ rápido", "✘ más lento")]
        for i, f in enumerate(filas_t):
            fila = VGroup(*[T(x, 26, color=AMARILLO if i == 0 else (VERDE if x.startswith("✔") else (ROJO if x.startswith("✘") else WHITE)))
                            for x in f])
            for j, el in enumerate(fila):
                el.move_to(RIGHT * (j - 1) * 3.8 + DOWN * i * 0.75)
            tabla.add(fila)
        tabla.move_to(UP * 0.4)
        with self.voz("Comparación. El árbol solo se entiende muy bien y es rápido, pero memoriza con facilidad y, si cambias un poco los datos, sale un árbol muy distinto."):
            self.play(FadeIn(tabla[0]), LaggedStart(*[FadeIn(f) for f in tabla[1:]], lag_ratio=0.3), run_time=2.5)
        self.decir("El Random Forest suele acertar más, memoriza mucho menos y es más estable. A cambio, es más lento y ya no puedes leer doscientos árboles para explicar una respuesta. Elige según lo que necesites.")
        self.limpiar()

        # ---------------- 5. IMPORTANCIA ----------------
        self.seccion(5, "Qué variables importan más")
        self.decir("El bosque nos regala algo muy útil: nos dice qué columnas le han servido más para acertar. Se llama importancia de variables.")
        imp = [("PageValues", 0.38), ("ExitRates", 0.10), ("Minutos en productos", 0.09), ("Páginas de producto", 0.08), ("BounceRates", 0.06), ("Mes", 0.04)]
        barras = VGroup()
        for i, (n, v) in enumerate(imp):
            lab = T(n, 22).move_to(LEFT * 3.2 + DOWN * i * 0.62, aligned_edge=RIGHT)
            lab.align_to(LEFT * 1.6, RIGHT)
            b = Rectangle(width=v * 16, height=0.4, fill_color=AMARILLO if i == 0 else AZUL, fill_opacity=0.9, stroke_width=0)
            b.next_to(lab, RIGHT, buff=0.25)
            barras.add(VGroup(lab, b))
        barras.move_to(DOWN * 0.1)
        with self.voz("Cada vez que una columna se usa en una pregunta y limpia las cajas, gana puntos. Se suman los puntos en todos los árboles, y sale este gráfico. En la práctica se saca con feature importances."):
            self.play(LaggedStart(*[FadeIn(b[0]) for b in barras], lag_ratio=0.1))
            self.play(LaggedStart(*[GrowFromEdge(b[1], LEFT) for b in barras], lag_ratio=0.2), run_time=3)
        with self.voz("PageValues gana con muchísima diferencia: ver páginas que suelen acabar en compra es la mejor pista. Después vienen la tasa de salida y el tiempo mirando productos."):
            self.play(Indicate(barras[0], color=AMARILLO))
        self.limpiar()
        paraguas = E("☂️", 100).shift(LEFT * 3)
        lluvia = E("🌧️", 100).shift(RIGHT * 3)
        fl = Arrow(paraguas.get_right(), lluvia.get_left(), buff=0.3, color=GRIS)
        tache = Cross(fl, stroke_color=ROJO, stroke_width=6).scale(0.5)
        with self.voz("Pero cuidado con una trampa. Que una variable sea importante no significa que sea la causa. Si ves a mucha gente con paraguas, puedes adivinar que llueve. Pero los paraguas no hacen llover."):
            self.play(FadeIn(paraguas), FadeIn(lluvia))
            self.play(GrowArrow(fl))
            self.play(Create(tache))
        fc = T("Importancia ≠ causa.  Ayuda a predecir, no explica el porqué.", 28, color=AMARILLO).shift(DOWN * 1.8)
        with self.voz("Igual aquí: PageValues ayuda a predecir la compra, pero no la provoca. Importancia no es lo mismo que causa."):
            self.play(Write(fc))
        self.limpiar()

        # ---------------- 6. DESBALANCE ----------------
        self.seccion(6, "Cuando acertar mucho no significa nada")
        gente = VGroup(*[Circle(radius=0.13, fill_color=ROJO, fill_opacity=0.9, stroke_width=0) for _ in range(100)]).arrange_in_grid(10, 10, buff=0.1)
        gente.shift(LEFT * 3.3 + DOWN * 0.1)
        for i in [3, 17, 22, 38, 41, 49, 55, 60, 67, 72, 78, 84, 89, 93, 98]:
            gente[i].set_fill(VERDE)
        tx = VGroup(T("De cada 100 visitas:", 28), T("85 no compran", 28, color=ROJO), T("15 compran", 28, color=VERDE)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).shift(RIGHT * 2.8 + UP * 1)
        with self.voz("En esta tienda, de cada cien visitas, unas ochenta y cinco no compran y solo quince compran. Cuando una respuesta es mucho más común que la otra, decimos que los datos están desbalanceados."):
            self.play(LaggedStart(*[FadeIn(g) for g in gente], lag_ratio=0.01), run_time=2)
            self.play(FadeIn(tx))
        vago = VGroup(E("🦥", 70), T("Modelo vago: dice SIEMPRE «no compra»", 24, color=NARANJA)).arrange(RIGHT, buff=0.2).shift(RIGHT * 2.8 + DOWN * 0.6)
        acc = T("Accuracy: 85%  ...pero no encuentra ni un comprador", 24, color=AMARILLO).shift(RIGHT * 2.5 + DOWN * 1.6)
        if acc.width > 6.6:
            acc.scale_to_fit_width(6.6)
        with self.voz("Ahora imagina un modelo vago que siempre dice no compra, sin mirar nada. ¿Cuánto acierta? ¡El ochenta y cinco por ciento! Parece muy bueno. Pero no ha encontrado ni un solo comprador, que era justo lo que queríamos."):
            self.play(FadeIn(vago, shift=LEFT * 0.3))
            self.play(Write(acc))
            self.play(*[Indicate(gente[i], color=VERDE, scale_factor=1.6) for i in [3, 17, 22, 38, 41, 49, 55, 60, 67, 72, 78, 84, 89, 93, 98]])
        self.decir("Por eso la accuracy, el porcentaje de aciertos, engaña cuando los datos están desbalanceados. Hacen falta otras notas, que vemos ahora.")
        self.limpiar()
        f1 = self.ficha("class_weight='balanced'", "Dar más peso a los pocos compradores: equivocarse con uno de ellos «cuenta más». Así el modelo no los ignora.", "⚖️", VERDE).shift(UP * 1.4)
        f2 = self.ficha("División estratificada", "Separar train y test manteniendo el mismo 85/15 en los dos. Como cortar una tarta de capas de arriba abajo.", "🍰", AZUL).shift(DOWN * 1.5)
        with self.voz("Dos ayudas. Class weight balanced: le decimos al modelo que equivocarse con un comprador cuenta mucho más, porque hay pocos. Así no los ignora."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y división estratificada: al separar estudio y examen, mantener la misma proporción de compradores en los dos. Como cortar una tarta de capas de arriba abajo: cada trozo lleva de todas las capas."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        ff = self.ficha("Fuga de información", "Que el modelo «vea» el examen mientras estudia. Todo lo que se aprende (codificar, ajustar) se hace SOLO con train.", "🕵️", ROJO)
        with self.voz("Y una regla de oro: el examen no se toca hasta el final. Si preparas los datos mirando también el test, el modelo hace trampa sin querer. Eso se llama fuga de información."):
            self.play(FadeIn(ff, shift=UP))
        self.limpiar()

        # ---------------- 7. MÉTRICAS ----------------
        self.seccion(7, "Precision, recall, F1 y ROC-AUC")
        self.decir("Para ver bien los aciertos y los fallos usamos la matriz de confusión. Imagina cien visitas del examen: quince compran de verdad. Nuestro modelo dice compra a veinte visitas.")
        etq = [("12", "Acierto:\ncompra y dijo compra", VERDE), ("3", "Fallo:\ncompró y dijo no", ROJO),
               ("8", "Falsa alarma:\nno compró y dijo compra", NARANJA), ("77", "Acierto:\nno compró y dijo no", VERDE)]
        celdas = VGroup()
        for k, (n, t, col) in enumerate(etq):
            i, j = divmod(k, 2)
            sq = Rectangle(width=3.6, height=1.7, stroke_color=GRIS, fill_color=col, fill_opacity=0.25)
            sq.move_to(RIGHT * (j - 0.5) * 3.6 + DOWN * (i - 0.5) * 1.7)
            txt = VGroup(T(n, 40, weight=BOLD), *[T(l, 18, color=GRIS) for l in t.split("\n")]).arrange(DOWN, buff=0.05).move_to(sq)
            celdas.add(VGroup(sq, txt))
        celdas.shift(RIGHT * 0.9 + DOWN * 0.15)
        cabc = VGroup(T("dijo compra", 22, color=AMARILLO).next_to(celdas[0], UP, buff=0.15),
                      T("dijo no", 22, color=AMARILLO).next_to(celdas[1], UP, buff=0.15),
                      T("compró", 22, color=AMARILLO).next_to(celdas[0], LEFT, buff=0.2),
                      T("no compró", 22, color=AMARILLO).next_to(celdas[2], LEFT, buff=0.2))
        with self.voz("Arriba, lo que dijo el modelo. A la izquierda, lo que pasó de verdad. Doce compradores bien encontrados. Tres compradores que se le escaparon."):
            self.play(FadeIn(cabc))
            self.play(FadeIn(celdas[0], scale=0.8))
            self.play(FadeIn(celdas[1], scale=0.8))
        with self.voz("Ocho falsas alarmas: dijo compra y no compraron. Y setenta y siete que no compraron y acertó."):
            self.play(FadeIn(celdas[2], scale=0.8))
            self.play(FadeIn(celdas[3], scale=0.8))
        self.limpiar()

        # pesca
        lago = Ellipse(width=5.5, height=3.2, fill_color="#1e3a8a", fill_opacity=0.6, stroke_color=AZUL).shift(LEFT * 3.3 + DOWN * 0.3)
        peces = VGroup(*[E("🐟", 38) for _ in range(5)])
        botas = VGroup(*[E("👢", 38) for _ in range(3)])
        for k, p in enumerate(peces):
            p.move_to(lago.get_center() + np.array([-1.7 + k * 0.85, 0.6 if k % 2 else -0.4, 0]))
        for k, b in enumerate(botas):
            b.move_to(lago.get_center() + np.array([-1.2 + k * 1.2, -1.0 if k % 2 else 0.1, 0]))
        with self.voz("Para entender precision y recall, piensa en pescar. Los peces son los compradores que queremos encontrar. Las botas viejas son las visitas que no compran."):
            self.play(FadeIn(lago), FadeIn(peces), FadeIn(botas))
        red = DashedVMobject(Circle(radius=1.25, color=AMARILLO, stroke_width=4), num_dashes=24).move_to(lago.get_center() + LEFT * 0.75 + DOWN * 0.1)
        with self.voz("Echamos la red. Dentro han quedado algunos peces, pero también alguna bota."):
            self.play(Create(red))
        pr = VGroup(T("Precision", 32, color=AZUL, weight=BOLD),
                    T("De lo que hay en la red,", 24), T("¿cuántos son peces?", 24),
                    T("12 / 20 = 60%", 30, color=AZUL)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).shift(RIGHT * 3.4 + UP * 1.6)
        rc = VGroup(T("Recall", 32, color=VERDE, weight=BOLD),
                    T("De todos los peces del lago,", 24), T("¿cuántos he pescado?", 24),
                    T("12 / 15 = 80%", 30, color=VERDE)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).shift(RIGHT * 3.4 + DOWN * 1.0)
        with self.voz("Precision: de todo lo que hay en la red, ¿cuántos son peces? Nuestro modelo dijo compra a veinte visitas y acertó doce. Doce entre veinte: sesenta por ciento."):
            self.play(FadeIn(pr[:3]))
            self.play(Write(pr[3]))
        with self.voz("Recall: de todos los peces que había en el lago, ¿cuántos he pescado? Había quince compradores y encontró doce. Doce entre quince: ochenta por ciento."):
            self.play(FadeIn(rc[:3]))
            self.play(Write(rc[3]))
        self.decir("Si echas una red gigante, pescas todos los peces, recall alto, pero también muchas botas, precision baja. Si la red es pequeñita, casi todo son peces, pero se te escapan muchos. Siempre hay que buscar el equilibrio.")
        self.limpiar()
        f1t = T("F1 = 2 × P × R / (P + R)", 36, color=AMARILLO).shift(UP * 1.9)
        f1c = T("2 × 0,6 × 0,8 / (0,6 + 0,8)  =  0,96 / 1,4  ≈  0,69", 30).next_to(f1t, DOWN, buff=0.4)
        with self.voz("Para tener una sola nota que junte las dos, se usa el F1. Es una media especial de precision y recall. Con nuestros números: dos por cero coma seis por cero coma ocho, entre uno coma cuatro. Sale un sesenta y nueve por ciento."):
            self.play(Write(f1t))
            self.play(Write(f1c), run_time=2.5)
        ff1 = self.ficha("F1-score", "Una nota que junta precision y recall. Si una de las dos es muy mala, el F1 también baja.", "🏅", AMARILLO).scale(0.8).shift(DOWN * 1.2)
        with self.voz("La gracia del F1 es que castiga si una de las dos es muy mala. Nuestro modelo vago, el que siempre decía no compra, tiene un F1 de cero. Por fin lo pillamos."):
            self.play(FadeIn(ff1, shift=UP))
        self.limpiar()

        # ROC
        ax = Axes(x_range=[0, 1, 0.5], y_range=[0, 1, 0.5], x_length=4.4, y_length=4.4, tips=False,
                  axis_config={"color": GRIS}).shift(LEFT * 3 + DOWN * 0.1)
        xl = T("falsas alarmas", 20, color=GRIS).next_to(ax, DOWN, buff=0.1)
        yl = T("compradores encontrados", 20, color=GRIS).rotate(PI / 2).next_to(ax, LEFT, buff=0.1)
        diag = DashedLine(ax.c2p(0, 0), ax.c2p(1, 1), color=GRIS)
        roc = ax.plot(lambda x: 1 - (1 - x) ** 4.5, x_range=[0, 1], color=VERDE, stroke_width=5)
        area = ax.get_area(roc, x_range=[0, 1], color=VERDE, opacity=0.25)
        with self.voz("Última métrica: la curva ROC y el AUC. El modelo no dice solo sí o no: da una probabilidad, por ejemplo setenta por ciento de que compre. Y tú decides a partir de qué porcentaje dices que sí."):
            self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        with self.voz("La curva ROC prueba todos los cortes posibles y dibuja cuántos compradores encuentras contra cuántas falsas alarmas das. La línea de puntos es tirar una moneda al aire."):
            self.play(Create(diag))
            self.play(Create(roc), run_time=2)
        auc = VGroup(T("AUC = el área verde", 30, color=VERDE),
                     T("0,5 = moneda al aire", 26, color=GRIS),
                     T("1 = perfecto", 26, color=AMARILLO),
                     T("En la práctica: ≈ 0,9", 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(RIGHT * 2.8 + UP * 0.3)
        with self.voz("Cuanto más se pega la curva a la esquina de arriba a la izquierda, mejor. Y el AUC es el área que queda debajo. Cero coma cinco es como adivinar a ciegas. Uno es perfecto."):
            self.play(FadeIn(area))
            self.play(LaggedStart(*[FadeIn(a, shift=LEFT * 0.2) for a in auc], lag_ratio=0.4), run_time=2.5)
        self.limpiar()

        # ---------------- 8. VALIDACIÓN CRUZADA ----------------
        self.seccion(8, "Validación cruzada y GridSearch")
        self.decir("Último paso. Si haces un solo examen de prueba, puedes tener suerte o mala suerte con las preguntas. La validación cruzada hace varios exámenes y saca la media.")
        trozos = VGroup()
        filas_cv = VGroup()
        notas = ["0,88", "0,91", "0,89", "0,90", "0,87"]
        for r in range(5):
            fila = VGroup(*[Rectangle(width=1.5, height=0.55, stroke_color=FONDO, stroke_width=3,
                                      fill_color=NARANJA if c == r else AZUL, fill_opacity=0.85) for c in range(5)]).arrange(RIGHT, buff=0)
            fila.shift(DOWN * r * 0.7)
            nt = T(notas[r], 24, color=AMARILLO).next_to(fila, RIGHT, buff=0.4)
            lab = T(f"Ronda {r + 1}", 22, color=GRIS).next_to(fila, LEFT, buff=0.3)
            filas_cv.add(VGroup(lab, fila, nt))
        filas_cv.move_to(UP * 0.5)
        ley = VGroup(VGroup(Square(0.3, fill_color=AZUL, fill_opacity=1, stroke_width=0), T("estudia", 22)).arrange(RIGHT),
                     VGroup(Square(0.3, fill_color=NARANJA, fill_opacity=1, stroke_width=0), T("examen", 22)).arrange(RIGHT)).arrange(RIGHT, buff=0.6).next_to(filas_cv, DOWN, buff=0.35)
        with self.voz("Partimos los datos de estudio en cinco trozos. En la primera ronda, el trozo naranja hace de examen y el modelo estudia con los otros cuatro."):
            self.play(FadeIn(ley), FadeIn(filas_cv[0][:2]))
            self.play(FadeIn(filas_cv[0][2]))
        with self.voz("En la segunda ronda, el examen es otro trozo. Y así cinco veces, hasta que todos los trozos han sido examen una vez."):
            for r in range(1, 5):
                self.play(FadeIn(filas_cv[r], shift=DOWN * 0.2), run_time=0.6)
        med = T("Media ≈ 0,89", 30, color=VERDE).next_to(filas_cv, RIGHT, buff=0.3).shift(LEFT * 0.2)
        med.next_to(filas_cv[2][2], RIGHT, buff=0.5)
        with self.voz("Al final hacemos la media de las cinco notas. Es una nota mucho más fiable que un solo examen. Esto se llama validación cruzada, o k fold, donde k es el número de trozos."):
            self.play(Write(med))
        self.limpiar()

        t = T("GridSearch: probar todas las combinaciones", 30, color=AMARILLO).to_edge(UP, buff=0.9)
        prof = ["3", "5", "10"]
        arb = ["50", "100", "200"]
        vals = [[0.84, 0.85, 0.85], [0.87, 0.88, 0.88], [0.88, 0.90, 0.89]]
        grid = VGroup()
        for i in range(3):
            for j in range(3):
                sq = Square(1.1, stroke_color=GRIS, fill_color=AZUL, fill_opacity=0.15)
                sq.move_to(RIGHT * (j - 1) * 1.1 + DOWN * (i - 1) * 1.1)
                grid.add(VGroup(sq, T("?", 28, color=GRIS).move_to(sq)))
        grid.shift(DOWN * 0.5 + RIGHT * 0.6)
        cg = VGroup(*[T(a, 24, color=AZUL).next_to(grid[j], UP, buff=0.15) for j, a in enumerate(arb)],
                    *[T(p, 24, color=NARANJA).next_to(grid[i * 3], LEFT, buff=0.2) for i, p in enumerate(prof)])
        lx = T("n_estimators", 22, color=AZUL).next_to(cg[:3], UP, buff=0.15)
        ly = T("max_depth", 22, color=NARANJA).next_to(cg[3:], LEFT, buff=0.3)
        with self.voz("¿Y qué profundidad pongo? ¿Cuántos árboles? En vez de adivinar, GridSearch prueba todas las combinaciones, como una tabla. Grid significa rejilla, y search, buscar."):
            self.play(Write(t))
            self.play(FadeIn(grid), FadeIn(cg), FadeIn(lx), FadeIn(ly))
        with self.voz("Para cada casilla entrena el modelo con validación cruzada y apunta la nota media. Y al final se queda con la mejor casilla. Por eso en sklearn se llama GridSearchCV: CV es de cross validation, validación cruzada."):
            anims = []
            for i in range(3):
                for j in range(3):
                    anims.append(Transform(grid[i * 3 + j][1], T(f"{vals[i][j]:.2f}".replace(".", ","), 24).move_to(grid[i * 3 + j][0])))
            self.play(LaggedStart(*anims, lag_ratio=0.15), run_time=3)
            self.play(grid[7][0].animate.set_fill(VERDE, opacity=0.6), Circumscribe(grid[7], color=VERDE))
        self.limpiar()
        lineas = [
            "from sklearn.model_selection import GridSearchCV",
            "",
            "rejilla = {'max_depth': [3, 5, 10],",
            "           'n_estimators': [50, 100, 200]}",
            "gs = GridSearchCV(RandomForestClassifier(), rejilla,",
            "                  cv=5, scoring='f1')",
            "gs.fit(X_train, y_train)",
            "print(gs.best_params_)",
        ]
        c = codigo(lineas, 24).shift(UP * 0.6)
        fl = c[1]
        self.play(FadeIn(c))
        expl = [
            ([2, 3], "Así queda en código. Primero la rejilla: las opciones que queremos probar."),
            ([4, 5], "cv igual a cinco: validación cruzada con cinco trozos. Y scoring f1: que elija por la nota F1, no por la accuracy, que ya sabemos que engaña."),
            ([6, 7], "fit hace todas las pruebas, y best params nos dice la combinación ganadora."),
        ]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[fl[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "Árbol = preguntas sí/no: raíz, nodos, ramas y hojas",
            "Elige la pregunta que deja grupos más puros (Gini, entropía)",
            "Gini = 1 − (p₁² + p₂²): 0 puro, 0,5 mitad y mitad",
            "Árbol sin límite memoriza → podar: max_depth, min_samples",
            "Random Forest = muchos árboles distintos que votan",
            "Bootstrap = sacar con reemplazo; cada árbol mira pocas columnas",
            "Importancia de variables ayuda a predecir, no es causa",
            "Datos desbalanceados: la accuracy engaña",
            "Precision = ¿lo que pesqué son peces? Recall = ¿cuántos pesqué?",
            "F1 junta las dos · AUC: 0,5 moneda, 1 perfecto",
            "Validación cruzada = 5 exámenes; GridSearch prueba combinaciones",
        ])
        with self.voz("Resumen de lo que tienes que saber. Un árbol es un juego de preguntas de sí o no, y elige las preguntas que dejan los grupos más puros, medido con Gini o entropía."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:3]], lag_ratio=0.4))
        with self.voz("Si no lo limitas, memoriza, y se poda con max depth y min samples. El Random Forest junta muchos árboles distintos que votan, gracias al bootstrap y a mirar pocas columnas."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[3:6]], lag_ratio=0.4))
        with self.voz("La importancia de variables dice qué pistas ayudan, pero no qué causa qué. Y con datos desbalanceados la accuracy engaña: mira precision, recall, F1 y AUC."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[6:10]], lag_ratio=0.4))
        with self.voz("Y para elegir los ajustes, validación cruzada y GridSearch."):
            self.play(FadeIn(filas[10], shift=RIGHT * 0.2))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("🌲", 120), T("¡Ya sabes lo básico de árboles y bosques!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Con esto ya puedes entender la práctica de los árboles y el Random Forest. Si algo no ha quedado claro, vuelve a ver esa parte. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
