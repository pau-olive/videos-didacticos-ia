from base import *
import math


def codigo(lineas, size=24):
    filas = VGroup(*[Text(l if l else " ", font=MONO, font_size=size, color="#e2e8f0") for l in lineas])
    filas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    caja = RoundedRectangle(corner_radius=0.2, width=filas.width + 0.6, height=filas.height + 0.5,
                            fill_color="#020617", fill_opacity=1, stroke_color=GRIS, stroke_width=1.5).move_to(filas)
    return VGroup(caja, filas)


def marca(fila, color=AMARILLO):
    return SurroundingRectangle(fila, color=color, buff=0.08, stroke_width=3)


def plano(xr=(0, 10), yr=(0, 10), w=6.4, h=4.8, xl="", yl=""):
    ax = Axes(x_range=[xr[0], xr[1], (xr[1] - xr[0]) / 5], y_range=[yr[0], yr[1], (yr[1] - yr[0]) / 5],
              x_length=w, y_length=h, tips=False, axis_config={"color": GRIS})
    etq = VGroup()
    if xl:
        etq.add(T(xl, 20, color=GRIS).next_to(ax.x_axis, DOWN, buff=0.12))
    if yl:
        etq.add(T(yl, 20, color=GRIS).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.12))
    return ax, etq


def puntos(ax, coords, color, r=0.09):
    return VGroup(*[Dot(ax.c2p(x, y), radius=r, color=color) for x, y in coords])


def matriz(datos, etiquetas, lado=1.0, size=30):
    n = len(datos)
    celdas = VGroup()
    for i in range(n):
        for j in range(n):
            v = datos[i][j]
            sq = Square(lado, stroke_color=GRIS, stroke_width=2,
                        fill_color=VERDE if i == j else ROJO,
                        fill_opacity=(0.25 + 0.06 * v) if i == j else (0.12 + 0.25 * v if v else 0.03))
            sq.move_to(RIGHT * (j - (n - 1) / 2) * lado + DOWN * (i - (n - 1) / 2) * lado)
            celdas.add(VGroup(sq, T(str(v), size)).move_to(sq))
    arriba = VGroup(*[T(l, 22, color=AMARILLO).move_to(celdas[j][0].get_center() + UP * (lado * 0.5 + 0.3)) for j, l in enumerate(etiquetas)])
    izq = VGroup(*[T(l, 22, color=AMARILLO).next_to(celdas[i * n][0], LEFT, buff=0.2) for i, l in enumerate(etiquetas)])
    return celdas, arriba, izq


class Video(Clase):
    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("MP3 · Programació d'IA  ·  Vídeo de repaso", "KNN: los vecinos más cercanos", "🏘️")
        self.decir("Hola Pau. En este vídeo vamos a entender KNN, uno de los algoritmos de inteligencia artificial más sencillos que existen. Y también uno de los que más salen en clase.")
        self.decir("Como siempre, desde cero. Cada palabra rara que aparezca, la explicamos con un ejemplo de la vida normal.")
        self.limpiar()

        mapa = self.lista([
            ("🏘️", "1. La idea: dime con quién andas"),
            ("🔎", "2. Cómo busca a sus vecinos"),
            ("📏", "3. Medir distancias: euclídea y Manhattan"),
            ("🎛️", "4. Elegir K"),
            ("⚖️", "5. Escalar: sueldo contra edad"),
            ("🌸", "6. El dataset Iris"),
            ("✅", "7. ¿Lo hace bien? Accuracy, precision, recall, F1"),
            ("😴", "8. El algoritmo perezoso: pros y contras"),
            ("💻", "9. La práctica: KNN desde cero y en 4 lenguajes"),
        ], size=26, buff=0.22)
        mapa.move_to(UP * 0.45)
        with self.voz("Este es el plan. Nueve pasos cortitos, de lo más fácil a lo más difícil."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.12), run_time=3)
        self.limpiar()

        # ---------------- 1. IDEA ----------------
        self.seccion(1, "La idea: dime con quién andas")
        centro = UP * 0.3
        perros = [(-1.3, 0.6), (1.2, 0.9), (-3.4, 1.9), (2.5, -1.7), (-5.2, -0.6)]
        gatos = [(0.9, -1.3), (3.4, 1.7), (-2.9, -1.5), (4.8, 0.1), (5.4, 2.1)]
        casas = VGroup()
        for lista_, mascota in [(perros, "🐶"), (gatos, "🐱")]:
            for x, y in lista_:
                c = E("🏠", 55)
                m = E(mascota, 34).next_to(c, UR, buff=-0.15)
                casas.add(VGroup(c, m).move_to(centro + RIGHT * x + UP * y))
        with self.voz("Imagina un barrio. En cada casa vive una familia, y unas tienen perro y otras tienen gato."):
            self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in casas], lag_ratio=0.1), run_time=2.5)
        nueva = VGroup(E("🏠", 55), T("?", 34, color=AMARILLO, weight=BOLD)).arrange(RIGHT, buff=0.05).move_to(centro)
        with self.voz("Llega una familia nueva al barrio. Tú no la conoces de nada. Si tuvieras que apostar, ¿dirías que tendrá perro o gato?"):
            self.play(FadeIn(nueva, scale=1.5))
            self.play(Indicate(nueva, color=AMARILLO))
        circ = DashedVMobject(Circle(radius=1.85, color=AMARILLO, stroke_width=4)).move_to(centro)
        with self.voz("Un truco sencillo: miras las casas que tiene más cerca. Las tres más cercanas, por ejemplo."):
            self.play(GrowFromCenter(circ), run_time=1.5)
            self.play(*[Indicate(casas[i], scale_factor=1.25) for i in (0, 1, 5)])
        votos = VGroup(VGroup(E("🐶", 40), T("perro: 2 votos", 30, color=VERDE)).arrange(RIGHT, buff=0.2),
                       VGroup(E("🐱", 40), T("gato: 1 voto", 30, color=GRIS)).arrange(RIGHT, buff=0.2)).arrange(DOWN, aligned_edge=LEFT)
        caja = SurroundingRectangle(votos, color=GRIS, fill_color="#1e293b", fill_opacity=0.95, buff=0.25, corner_radius=0.2)
        panel = VGroup(caja, votos).to_corner(DR, buff=0.4).shift(UP * 1.0)
        with self.voz("Dos de esas tres casas tienen perro y una tiene gato. Gana perro por mayoría. Así que apuestas a que la familia nueva tendrá perro."):
            self.play(FadeIn(panel, shift=LEFT))
            self.play(Transform(nueva[1], E("🐶", 40).move_to(nueva[1])))
        self.decir("Eso es KNN. Ni más ni menos. Para adivinar algo de alguien nuevo, miras a los que más se le parecen, y haces lo que diga la mayoría. Como el refrán: dime con quién andas y te diré quién eres.")
        self.limpiar()

        nombre = VGroup(T("K", 90, color=AMARILLO, weight=BOLD), T("N", 90, color=AZUL, weight=BOLD), T("N", 90, color=VERDE, weight=BOLD)).arrange(RIGHT, buff=0.15).shift(UP * 1.6)
        sig = VGroup(T("K = cuántos vecinos miras", 32, color=AMARILLO),
                     T("Nearest = más cercanos", 32, color=AZUL),
                     T("Neighbors = vecinos", 32, color=VERDE)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(nombre, DOWN, buff=0.6)
        with self.voz("El nombre viene del inglés: K Nearest Neighbors. Nearest significa los más cercanos. Neighbors, vecinos. Y la K es simplemente un número: cuántos vecinos miras. En el barrio, K era tres."):
            self.play(Write(nombre))
            self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in sig], lag_ratio=0.5), run_time=2.5)
        self.limpiar()
        f1 = self.ficha("Clasificar", "Decidir a qué grupo pertenece algo: ¿perro o gato? ¿spam o no spam? Cada grupo posible se llama clase.", "🗂️").shift(UP * 1.5)
        f2 = self.ficha("Supervisado", "Aprende con ejemplos que ya traen la respuesta correcta (la etiqueta), como un profe que corrige.", "🧑‍🏫", VERDE).shift(DOWN * 1.3)
        with self.voz("Dos palabras. Clasificar: decidir a qué grupo pertenece algo. Perro o gato, spam o no spam. Cada grupo posible se llama clase."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y KNN es aprendizaje supervisado: los ejemplos que tiene ya traen la respuesta correcta, que se llama etiqueta. En el barrio, ya sabíamos qué mascota tenía cada casa."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 2. VECINOS ----------------
        self.seccion(2, "Cómo busca a sus vecinos")
        ax, etq = plano(xl="peso →", yl="lo roja que es →")
        VGroup(ax, etq).move_to(LEFT * 2.6 + UP * 0.25)
        rojos = [(6.5, 7.5), (7.5, 8.2), (8.3, 6.8), (6.2, 5.9), (8.0, 5.3), (5.8, 8.6), (8.8, 8.8), (6.9, 6.4)]
        verdes = [(2.5, 3.0), (3.5, 2.0), (1.8, 4.5), (4.2, 3.8), (2.6, 5.6), (4.6, 5.1), (2.2, 1.6), (5.0, 2.6)]
        pr, pv = puntos(ax, rojos, ROJO, 0.11), puntos(ax, verdes, VERDE, 0.11)
        ley = VGroup(VGroup(E("🍎", 40), T("manzana", 26, color=ROJO)).arrange(RIGHT, buff=0.2),
                     VGroup(E("🍐", 40), T("pera", 26, color=VERDE)).arrange(RIGHT, buff=0.2)).arrange(DOWN, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 2.2)
        with self.voz("Ahora lo mismo, pero como lo ve el ordenador. Tenemos frutas: manzanas y peras. De cada fruta medimos dos cosas: cuánto pesa y lo roja que es."):
            self.play(Create(ax), FadeIn(etq), FadeIn(ley))
        with self.voz("Cada fruta es un punto en este dibujo. Cuanto más a la derecha, más pesa. Cuanto más arriba, más roja. Las manzanas quedan arriba a la derecha, y las peras abajo a la izquierda."):
            self.play(LaggedStart(*[GrowFromCenter(p) for p in [*pr, *pv]], lag_ratio=0.08), run_time=2.5)
        fc = self.ficha("Característica (feature)", "Cada cosa que medimos de un ejemplo: peso, color, edad, precio...", "📐", NARANJA).scale(0.62).move_to(RIGHT * 3.6 + DOWN * 0.9)
        with self.voz("Cada cosa que medimos se llama característica, o feature en inglés. Aquí tenemos dos características, así que nos cabe en un dibujo plano."):
            self.play(FadeIn(fc, shift=UP))
        self.play(FadeOut(fc))
        N = (5.4, 5.9)
        nuevo = Star(5, outer_radius=0.2, color=WHITE, fill_opacity=1).move_to(ax.c2p(*N))
        q = T("¿?", 30, color=AMARILLO).next_to(nuevo, UL, buff=0.05)
        with self.voz("Ahora llega una fruta nueva, esta estrella blanca. No sabemos qué es. ¿Manzana o pera? KNN lo resuelve en tres pasos."):
            self.play(GrowFromCenter(nuevo), FadeIn(q))
        todos = [(p, c, ROJO) for p, c in zip(pr, rojos)] + [(p, c, VERDE) for p, c in zip(pv, verdes)]
        lineas = VGroup(*[Line(nuevo.get_center(), d.get_center(), stroke_width=1.5, color=GRIS, stroke_opacity=0.7) for d, _, _ in todos])
        paso = T("Paso 1: medir la distancia a TODOS", 26, color=AMARILLO).move_to(RIGHT * 3.6 + UP * 0.6)
        with self.voz("Paso uno: medir la distancia desde la fruta nueva hasta todas las demás. A todas, una por una."):
            self.play(Write(paso))
            self.play(LaggedStart(*[Create(l) for l in lineas], lag_ratio=0.06), run_time=2.5)
        dist = sorted([(math.dist(N, c), i) for i, (_, c, _) in enumerate(todos)])
        K = 5
        cerca = [i for _, i in dist[:K]]
        paso2 = T("Paso 2: quedarse con los K más cercanos", 26, color=AMARILLO).move_to(paso)
        radio = (ax.c2p(dist[K - 1][0], 0)[0] - ax.c2p(0, 0)[0]) + 0.15
        circ = Circle(radius=radio, color=AMARILLO, stroke_width=4).move_to(nuevo)
        with self.voz("Paso dos: ordenarlas de más cerca a más lejos y quedarnos con las K más cercanas. Vamos a usar K igual a cinco. Mira cómo crece el círculo hasta atrapar a cinco vecinos."):
            self.play(Transform(paso, paso2))
            self.play(*[l.animate.set_stroke(opacity=0.12) for i, l in enumerate(lineas) if i not in cerca],
                      *[l.animate.set_stroke(color=AMARILLO, width=3, opacity=1) for i, l in enumerate(lineas) if i in cerca])
            self.play(GrowFromCenter(circ), run_time=2)
            self.play(*[todos[i][0].animate.scale(1.6) for i in cerca])
        nr = sum(1 for i in cerca if todos[i][2] == ROJO)
        nv = K - nr
        assert nr == 3 and nv == 2
        paso3 = T("Paso 3: votar", 26, color=AMARILLO).move_to(paso)
        vot = VGroup(VGroup(E("🍎", 36), T(f"manzana: {nr}", 28, color=ROJO)).arrange(RIGHT, buff=0.2),
                     VGroup(E("🍐", 36), T(f"pera: {nv}", 28, color=VERDE)).arrange(RIGHT, buff=0.2)).arrange(DOWN, aligned_edge=LEFT).next_to(paso3, DOWN, buff=0.4)
        with self.voz("Paso tres: votar. De los cinco vecinos, tres son manzanas y dos son peras. Gana manzana, tres a dos."):
            self.play(Transform(paso, paso3))
            self.play(FadeIn(vot, shift=UP * 0.2))
        with self.voz("Así que KNN dice: la fruta nueva es una manzana. Esa respuesta se llama predicción."):
            self.play(nuevo.animate.set_color(ROJO), FadeOut(q), Indicate(vot[0], color=ROJO))
        self.limpiar()
        fd = self.ficha("Distancia", "Un número que dice lo diferentes que son dos ejemplos. Distancia pequeña = se parecen mucho.", "📏", AZUL).shift(UP * 1.5)
        fv = self.ficha("Votación por mayoría", "Cada vecino vota su clase y gana la más repetida. Si es un número (regresión), se hace la media.", "🗳️", VERDE).shift(DOWN * 1.3)
        with self.voz("Fíjate en la idea clave: distancia significa parecido. Si dos frutas están muy cerca en el dibujo, es que se parecen mucho. Si están lejos, son muy distintas."):
            self.play(FadeIn(fd, shift=UP))
        with self.voz("Y la votación: cada vecino vota su clase y gana la más repetida. Si en vez de una clase queremos adivinar un número, como el precio de un piso, se hace la media de los vecinos. A eso se le llama regresión."):
            self.play(FadeIn(fv, shift=UP))
        self.limpiar()
        pisos = VGroup(*[VGroup(E("🏢", 60), T(p, 26, color=AZUL)).arrange(DOWN, buff=0.15) for p in ["200.000 €", "220.000 €", "240.000 €"]]).arrange(RIGHT, buff=1.0).shift(LEFT * 2 + UP * 0.6)
        res = VGroup(E("🏠", 70), T("media = 220.000 €", 30, color=VERDE)).arrange(DOWN, buff=0.2).shift(RIGHT * 4 + UP * 0.6)
        fl = Arrow(pisos.get_right(), res.get_left(), color=VERDE, buff=0.3)
        with self.voz("Por ejemplo: tu piso se parece mucho a tres pisos que se vendieron por doscientos, doscientos veinte y doscientos cuarenta mil euros. La media es doscientos veinte mil. Esa es la predicción."):
            self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in pisos], lag_ratio=0.3))
            self.play(GrowArrow(fl), FadeIn(res))
        pond = T("Variante: votación ponderada → el vecino más cercano vota más fuerte (peso = 1 / distancia)", 24, color=GRIS).shift(DOWN * 1.8)
        with self.voz("Y una variante que sale en los apuntes: la votación ponderada. Los vecinos más cercanos votan más fuerte que los lejanos. Su voto vale uno dividido entre su distancia: cuanto más cerca, más vale."):
            self.play(FadeIn(pond))
        self.limpiar()

        # ---------------- 3. DISTANCIAS ----------------
        self.seccion(3, "Medir distancias: euclídea y Manhattan")
        self.decir("Hemos dicho medir la distancia. Pero, ¿cómo se mide? Hay dos formas que tienes que conocer.")
        cuad = NumberPlane(x_range=[0, 6, 1], y_range=[0, 6, 1], x_length=4.6, y_length=4.6,
                           background_line_style={"stroke_color": "#334155", "stroke_width": 1},
                           axis_config={"stroke_color": GRIS}).move_to(LEFT * 3.6 + UP * 0.2)
        A, B = cuad.c2p(1, 1), cuad.c2p(4, 5)
        dA, dB = Dot(A, color=AZUL, radius=0.12), Dot(B, color=ROJO, radius=0.12)
        tA, tB = T("A (1, 1)", 24, color=AZUL).next_to(dA, DOWN, buff=0.15), T("B (4, 5)", 24, color=ROJO).next_to(dB, UP, buff=0.15)
        with self.voz("Tenemos dos puntos. El punto A está en uno, uno. Y el punto B en cuatro, cinco. El primer número es cuánto a la derecha, y el segundo cuánto arriba."):
            self.play(Create(cuad), run_time=1.2)
            self.play(FadeIn(dA, tA), FadeIn(dB, tB))
        recta = Line(A, B, color=AMARILLO, stroke_width=6)
        e1 = T("Euclídea: la línea recta", 30, color=AMARILLO, weight=BOLD).move_to(RIGHT * 2.8 + UP * 2.6)
        with self.voz("La primera es la distancia euclídea. Es la de toda la vida: la línea recta entre los dos puntos. Como si fueras volando, en línea recta."):
            self.play(Write(e1))
            self.play(Create(recta))
        C = cuad.c2p(4, 1)
        hx = Line(A, C, color=AZUL, stroke_width=6)
        hy = Line(C, B, color=ROJO, stroke_width=6)
        lx = T("3", 30, color=AZUL, weight=BOLD).next_to(hx, DOWN, buff=0.12)
        ly = T("4", 30, color=ROJO, weight=BOLD).next_to(hy, RIGHT, buff=0.12)
        with self.voz("Para calcularla, dibujamos un triángulo. En horizontal, de uno a cuatro, hay tres pasos. En vertical, de uno a cinco, hay cuatro."):
            self.play(Create(hx), FadeIn(lx))
            self.play(Create(hy), FadeIn(ly))
        cu = VGroup(T("d = √( 3² + 4² )", 32), T("  = √( 9 + 16 )", 32), T("  = √25", 32), T("  = 5", 34, color=AMARILLO, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(e1, DOWN, buff=0.45)
        with self.voz("Y aplicamos el teorema de Pitágoras, el del colegio. Tres al cuadrado, nueve. Cuatro al cuadrado, dieciséis. Sumamos: veinticinco. Y la raíz cuadrada de veinticinco es cinco. La distancia recta es cinco."):
            for linea in cu:
                self.play(Write(linea), run_time=0.9)
        self.play(Indicate(recta, color=AMARILLO))
        gen = T("Con 4 medidas: √( dif₁² + dif₂² + dif₃² + dif₄² )", 24, color=GRIS).next_to(cu, DOWN, buff=0.4)
        with self.voz("Si en vez de dos medidas hay cuatro, es igual: restas cada medida, la elevas al cuadrado, lo sumas todo y haces la raíz. Ya no lo podemos dibujar, pero la cuenta funciona igual."):
            self.play(FadeIn(gen))
        self.limpiar()

        ciudad = NumberPlane(x_range=[0, 6, 1], y_range=[0, 6, 1], x_length=4.6, y_length=4.6,
                             background_line_style={"stroke_color": GRIS, "stroke_width": 5, "stroke_opacity": 0.6},
                             axis_config={"stroke_color": GRIS, "stroke_width": 5}).move_to(LEFT * 3.6 + UP * 0.2)
        edif = VGroup(*[E("🏢", 34).move_to(ciudad.c2p(i + 0.5, j + 0.5)) for i in range(6) for j in range(6) if (i, j) not in []])
        A, B = ciudad.c2p(1, 1), ciudad.c2p(4, 5)
        dA, dB = Dot(A, color=AZUL, radius=0.14), Dot(B, color=ROJO, radius=0.14)
        t2 = T("Manhattan: por las calles", 30, color=VERDE, weight=BOLD).move_to(RIGHT * 2.8 + UP * 2.6)
        with self.voz("La segunda es la distancia Manhattan. Se llama así por el barrio de Nueva York, donde las calles son una cuadrícula perfecta, como el Eixample de Barcelona."):
            self.play(Create(ciudad), LaggedStart(*[FadeIn(e) for e in edif], lag_ratio=0.02), run_time=2)
            self.play(Write(t2), FadeIn(dA), FadeIn(dB))
        taxi = E("🚕", 40).move_to(A)
        ruta = VMobject(color=VERDE, stroke_width=7).set_points_as_corners([A, ciudad.c2p(4, 1), B])
        with self.voz("En una ciudad así no puedes ir volando en línea recta: hay edificios. Tienes que ir por las calles, como un taxi. Tres calles a la derecha y cuatro hacia arriba."):
            self.play(FadeIn(taxi))
            self.play(Create(ruta), MoveAlongPath(taxi, ruta), run_time=3, rate_func=linear)
        cm = VGroup(T("d = |4 − 1| + |5 − 1|", 32), T("  = 3 + 4", 32), T("  = 7", 34, color=VERDE, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(t2, DOWN, buff=0.45)
        with self.voz("La cuenta es todavía más fácil: sumas lo que te mueves en horizontal y lo que te mueves en vertical. Tres más cuatro, siete. Las barritas verticales significan valor absoluto: quitar el signo menos si lo hay."):
            for linea in cm:
                self.play(Write(linea), run_time=0.9)
        comp = VGroup(T("Euclídea = 5  (volando)", 28, color=AMARILLO), T("Manhattan = 7  (en taxi)", 28, color=VERDE)).arrange(DOWN, aligned_edge=LEFT).next_to(cm, DOWN, buff=0.5)
        with self.voz("Así que entre los mismos dos puntos, en línea recta hay cinco, y por las calles hay siete. Las dos son distancias válidas; la más usada en KNN es la euclídea."):
            self.play(FadeIn(comp, shift=UP * 0.2))
        self.limpiar()

        # ---------------- 4. ELEGIR K ----------------
        self.seccion(4, "Elegir K")
        self.decir("Ahora, la gran pregunta. ¿A cuántos vecinos miro? ¿Uno? ¿Cinco? ¿Cincuenta? Ese número, la K, lo eliges tú.")
        fh = self.ficha("Hiperparámetro", "Un ajuste que eliges TÚ antes de usar el modelo. Como elegir la temperatura del horno antes de hornear.", "🎛️", MORADO)
        with self.voz("A estos ajustes que eliges tú, y no la máquina, se les llama hiperparámetros. Es como la temperatura del horno: la eliges antes de meter el pastel. La K de KNN es un hiperparámetro."):
            self.play(FadeIn(fh, shift=UP))
        self.limpiar()
        ax, etq = plano(w=6.0, h=4.6)
        VGroup(ax, etq).move_to(LEFT * 2.8 + UP * 0.25)
        verdes2 = [(2, 3), (3, 2), (2.6, 4.6), (4, 4), (3.4, 5.5), (1.5, 5.5), (4.8, 2.6), (1.6, 1.8), (5.0, 4.8), (3.2, 3.4)]
        rojos2 = [(7.5, 7.5), (8.3, 6), (6.8, 8.6), (8.6, 8.4), (7.1, 6.4), (3.9, 3.1)]
        pv2, pr2 = puntos(ax, verdes2, VERDE, 0.11), puntos(ax, rojos2, ROJO, 0.11)
        with self.voz("Mira este caso. Hay una zona llena de peras verdes. Pero, por casualidad, en medio hay una manzana rara, metida donde no toca. A eso le llamamos ruido: un dato raro o equivocado."):
            self.play(Create(ax), LaggedStart(*[GrowFromCenter(p) for p in [*pv2, *pr2]], lag_ratio=0.06), run_time=2.5)
            self.play(Indicate(pr2[-1], color=ROJO, scale_factor=2))
        N2 = (3.75, 3.45)
        nuevo = Star(5, outer_radius=0.2, color=WHITE, fill_opacity=1).move_to(ax.c2p(*N2))
        todos2 = [(c, VERDE) for c in verdes2] + [(c, ROJO) for c in rojos2]
        d2 = sorted([(math.dist(N2, c), col) for c, col in todos2])
        assert d2[0][1] == ROJO
        r1 = (ax.c2p(d2[0][0], 0)[0] - ax.c2p(0, 0)[0]) + 0.13
        c1 = Circle(radius=r1, color=AMARILLO, stroke_width=4).move_to(nuevo)
        tk1 = VGroup(T("K = 1", 34, color=AMARILLO, weight=BOLD), T("→ dice MANZANA", 28, color=ROJO), T("se deja engañar por el ruido", 24, color=GRIS)).arrange(DOWN, aligned_edge=LEFT).move_to(RIGHT * 3.7 + UP * 1.8)
        with self.voz("Llega una fruta nueva justo al lado de esa manzana rara. Con K igual a uno, solo miramos al vecino más cercano, que es la manzana rara. Y KNN dice: manzana. Seguramente se equivoca."):
            self.play(GrowFromCenter(nuevo))
            self.play(GrowFromCenter(c1))
            self.play(FadeIn(tk1, shift=LEFT * 0.2))
        nv5 = sum(1 for _, col in d2[:5] if col == VERDE)
        assert nv5 == 4
        r5 = (ax.c2p(d2[4][0], 0)[0] - ax.c2p(0, 0)[0]) + 0.13
        c5 = Circle(radius=r5, color=AMARILLO, stroke_width=4).move_to(nuevo)
        tk5 = VGroup(T("K = 5", 34, color=AMARILLO, weight=BOLD), T("→ 4 peras, 1 manzana: PERA", 28, color=VERDE), T("el ruido pierde la votación", 24, color=GRIS)).arrange(DOWN, aligned_edge=LEFT).next_to(tk1, DOWN, buff=0.45, aligned_edge=LEFT)
        with self.voz("Con K igual a cinco, el círculo crece. Ahora hay cuatro peras y una manzana. Gana pera. El dato raro ya no nos engaña, porque pierde la votación."):
            self.play(Transform(c1, c5), run_time=1.5)
            self.play(FadeIn(tk5, shift=LEFT * 0.2))
        self.limpiar()

        cols_ = VGroup(
            VGroup(T("K muy pequeño", 30, color=ROJO, weight=BOLD), E("😵‍💫", 70), T("Nervioso: hace caso a", 24), T("cualquier dato raro", 24), T("= overfitting", 26, color=ROJO)).arrange(DOWN, buff=0.2),
            VGroup(T("K equilibrado", 30, color=VERDE, weight=BOLD), E("😌", 70), T("Escucha a varios", 24), T("y no se deja engañar", 24), T("= ¡bien!", 26, color=VERDE)).arrange(DOWN, buff=0.2),
            VGroup(T("K enorme", 30, color=NARANJA, weight=BOLD), E("🥱", 70), T("Mira a casi todos:", 24), T("siempre gana el grupo grande", 24), T("= underfitting", 26, color=NARANJA)).arrange(DOWN, buff=0.2),
        ).arrange(RIGHT, buff=0.7).shift(UP * 0.4)
        with self.voz("Resumiendo. Con K muy pequeño, el modelo es muy nervioso: hace caso a cualquier dato raro. Eso es el overfitting: aprenderse los datos de memoria, ruido incluido."):
            self.play(FadeIn(cols_[0], shift=UP * 0.2))
        with self.voz("Con K enorme pasa lo contrario: mira a casi todo el mundo, y siempre gana el grupo más numeroso, aunque esté lejísimos. Ignora los detalles. Eso es underfitting."):
            self.play(FadeIn(cols_[2], shift=UP * 0.2))
        with self.voz("Lo bueno está en el medio, como en el cuento de Ricitos de Oro: ni muy poco, ni demasiado."):
            self.play(FadeIn(cols_[1], shift=UP * 0.2))
        self.limpiar()
        imp = VGroup(T("Truco: K impar", 34, color=AMARILLO, weight=BOLD), T("Con 2 clases y K = 4 puede salir 2 contra 2: ¡empate!", 28), T("Con K = 3, 5, 7... nunca hay empate.", 28, color=VERDE)).arrange(DOWN, buff=0.35).shift(UP * 1.2)
        with self.voz("Un truco: cuando solo hay dos clases, usa una K impar. Si K es cuatro, puede salir dos contra dos, y hay empate. Con tres, cinco o siete, nunca empata."):
            self.play(FadeIn(imp, shift=UP * 0.2))
        self.limpiar()
        ks = [1, 3, 5, 7, 9, 15, 25]
        acc = [88, 93, 96, 96, 94, 90, 82]
        ax3 = Axes(x_range=[0, 8, 1], y_range=[70, 100, 10], x_length=8, y_length=3.6, tips=False, axis_config={"color": GRIS}).shift(DOWN * 0.3)
        barras = VGroup()
        for i, (k, a) in enumerate(zip(ks, acc)):
            b = Rectangle(width=0.7, height=ax3.c2p(0, a)[1] - ax3.c2p(0, 70)[1], fill_color=AZUL, fill_opacity=0.85, stroke_width=0)
            b.move_to(ax3.c2p(i + 1, 70), aligned_edge=DOWN)
            barras.add(b)
        nk = VGroup(*[T(f"K={k}", 20, color=GRIS).next_to(ax3.c2p(i + 1, 70), DOWN, buff=0.15) for i, k in enumerate(ks)])
        na = VGroup(*[T(f"{a}%", 20).next_to(b, UP, buff=0.08) for a, b in zip(acc, barras)])
        tit = T("Aciertos en validación para cada K", 28, color=AMARILLO).next_to(ax3, UP, buff=0.5)
        with self.voz("¿Y cómo se elige la K en la práctica? Probando. Pruebas varias K y miras cuántos aciertos saca cada una en un examen de prueba, que se llama validación."):
            self.play(Write(tit), Create(ax3), FadeIn(nk))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in barras], lag_ratio=0.2), FadeIn(na), run_time=3)
        with self.voz("Aquí, K igual a uno acierta menos, por nervioso. Las K muy grandes también bajan, por perezosas. Y la mejor está en el medio: K igual a cinco."):
            self.play(Indicate(barras[0], color=ROJO), Indicate(barras[6], color=ROJO))
            self.play(barras[2].animate.set_fill(VERDE), Indicate(barras[2], color=VERDE))
        fcv = self.ficha("Validación cruzada", "Repetir el examen de prueba varias veces con trozos distintos de los datos y hacer la media. Así la nota es más fiable.", "🔄", AZUL).scale(0.6).to_corner(UR, buff=0.2)
        with self.voz("Y si repites esa prueba varias veces, cada vez con un trozo distinto de los datos como examen, y haces la media, se llama validación cruzada. Es más fiable que un solo examen."):
            self.play(FadeIn(fcv, shift=DOWN))
        self.limpiar()

        # ---------------- 5. ESCALAR ----------------
        self.seccion(5, "Escalar: sueldo contra edad")
        self.decir("Ahora una trampa muy importante, que cae en los exámenes. Imagina que de cada persona medimos dos cosas: la edad y el sueldo.")
        gente = [("👩", "Ana", 25, 30000, AZUL), ("👴", "Luis", 60, 31000, NARANJA), ("👧", "Marta", 26, 35000, VERDE)]
        filas = VGroup()
        for em, n, ed, su, c in gente:
            filas.add(VGroup(E(em, 50), T(n, 30, color=c, weight=BOLD), T(f"{ed} años", 30), T(f"{su:,} €".replace(",", "."), 30)))
        for f in filas:
            f[1].next_to(f[0], RIGHT, buff=0.3)
        filas.arrange(DOWN, buff=0.35, aligned_edge=LEFT).shift(LEFT * 3.5 + UP * 1.0)
        for f in filas:
            f[2].move_to([-2.3, f[0].get_y(), 0])
            f[3].move_to([0.2, f[0].get_y(), 0])
        with self.voz("Ana tiene veinticinco años y cobra treinta mil euros. Luis tiene sesenta años y cobra treinta y un mil. Y Marta tiene veintiséis años y cobra treinta y cinco mil."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas], lag_ratio=0.4), run_time=2.5)
        preg = T("¿Quién se parece más a Ana?", 32, color=AMARILLO).move_to(RIGHT * 3.8 + UP * 2.2)
        with self.voz("Pregunta: ¿quién se parece más a Ana? Tú dirías Marta, claro: tienen casi la misma edad y cobran parecido."):
            self.play(Write(preg))
        cal = VGroup(T("Ana ↔ Luis:", 26, color=NARANJA), T("edad: 35   sueldo: 1.000", 24), T("distancia ≈ 1.000", 26, color=NARANJA, weight=BOLD),
                     T("Ana ↔ Marta:", 26, color=VERDE), T("edad: 1   sueldo: 5.000", 24), T("distancia ≈ 5.000", 26, color=VERDE, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(preg, DOWN, buff=0.4)
        with self.voz("Pero vamos a calcular la distancia. Entre Ana y Luis hay treinta y cinco años de diferencia, pero solo mil euros. La distancia sale más o menos mil."):
            self.play(FadeIn(cal[:3], shift=UP * 0.2))
        with self.voz("Entre Ana y Marta hay solo un año de diferencia, pero cinco mil euros. La distancia sale cinco mil."):
            self.play(FadeIn(cal[3:], shift=UP * 0.2))
        mal = T("¡KNN dice que Ana se parece más a Luis! ✗", 28, color=ROJO, weight=BOLD).to_edge(DOWN, buff=1.2)
        with self.voz("Resultado: KNN cree que Ana se parece más a Luis, un señor de sesenta años. ¿Por qué? Porque el sueldo son números enormes, de miles, y la edad son números pequeñitos. El sueldo manda en la distancia y la edad casi no cuenta."):
            self.play(Write(mal))
            self.play(Indicate(filas[1], color=ROJO))
        self.limpiar()
        bal = VGroup(Line(LEFT * 3, RIGHT * 3, color=GRIS, stroke_width=6).rotate(-0.35), Triangle(color=GRIS, fill_opacity=1).scale(0.4)).shift(UP * 0.3)
        bal[1].next_to(bal[0].get_center(), DOWN, buff=0)
        pesoA = VGroup(E("💰", 90), T("sueldo", 26, color=AMARILLO)).arrange(DOWN, buff=0.1).next_to(bal[0].get_right(), UP, buff=0.05)
        pesoB = VGroup(E("🎂", 50), T("edad", 26, color=AZUL)).arrange(DOWN, buff=0.1).next_to(bal[0].get_left(), UP, buff=0.05)
        pesoA.next_to(bal[0].get_end(), UP, buff=0.0)
        pesoB.next_to(bal[0].get_start(), UP, buff=0.0)
        with self.voz("Es como una balanza trucada: el sueldo pesa muchísimo más solo porque se mide con números más grandes."):
            self.play(Create(bal), FadeIn(pesoA), FadeIn(pesoB))
        bal2 = Line(LEFT * 3, RIGHT * 3, color=GRIS, stroke_width=6).move_to(bal[0])
        with self.voz("La solución es escalar: poner todas las características en la misma escala, por ejemplo de cero a uno. Así todas pesan lo mismo."):
            self.play(Transform(bal[0], bal2), pesoA.animate.next_to(bal2.get_end(), UP, buff=0).scale(0.7), pesoB.animate.next_to(bal2.get_start(), UP, buff=0).scale(1.2))
        self.limpiar()
        form = T("valor escalado = (valor − mínimo) ÷ (máximo − mínimo)", 30, color=AMARILLO).shift(UP * 2.2)
        ej = VGroup(T("Edad de 18 a 68 años:   Ana 25  →  (25 − 18) ÷ 50 = 0,14", 26),
                    T("Sueldo de 20.000 a 70.000 €:   Ana 30.000  →  0,20", 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(form, DOWN, buff=0.5)
        with self.voz("La forma más común se llama normalizar. A cada valor le restas el mínimo y lo divides entre el rango, el máximo menos el mínimo. El más pequeño queda en cero y el más grande en uno."):
            self.play(Write(form), run_time=2)
            self.play(FadeIn(ej, shift=UP * 0.2))
        bien = VGroup(T("Ya escalado:", 28, color=GRIS), T("Ana ↔ Luis ≈ 0,70", 30, color=NARANJA), T("Ana ↔ Marta ≈ 0,10  ✓", 30, color=VERDE, weight=BOLD)).arrange(RIGHT, buff=0.5).next_to(ej, DOWN, buff=0.6)
        with self.voz("Y ahora sí: la distancia entre Ana y Marta sale muy pequeña, y entre Ana y Luis, grande. Marta es la más parecida, como esperábamos."):
            self.play(FadeIn(bien, shift=UP * 0.2))
        self.limpiar()
        fn = self.ficha("Normalizar / estandarizar", "Poner todas las medidas en la misma escala para que ninguna mande solo por usar números grandes.", "⚖️", AMARILLO).shift(UP * 1.4)
        fe = self.ficha("Estandarizar (StandardScaler)", "Otra forma: restar la media y dividir por la desviación típica. Quedan centrados en 0.", "📊", AZUL).shift(DOWN * 1.4)
        with self.voz("Apunta esto: en KNN, escalar es obligatorio. Normalizar es dejarlo todo entre cero y uno."):
            self.play(FadeIn(fn, shift=UP))
        with self.voz("Y estandarizar es otra forma parecida: restar la media y dividir por la desviación típica, que mide lo separados que están los datos. En Python se hace con StandardScaler."):
            self.play(FadeIn(fe, shift=UP))
        self.limpiar()

        # ---------------- 6. IRIS ----------------
        self.seccion(6, "El dataset Iris")
        flores = VGroup(*[VGroup(E(e, 90), T(n, 28, color=c, weight=BOLD)).arrange(DOWN, buff=0.2) for e, n, c in
                          [("🌸", "setosa", ROJO), ("🌷", "versicolor", MORADO), ("🌺", "virginica", AZUL)]]).arrange(RIGHT, buff=1.4).shift(UP * 1.0)
        with self.voz("En las prácticas de KNN usáis un dataset famosísimo: Iris. Iris es un tipo de flor, el lirio. Y hay tres especies: setosa, versicolor y virginica."):
            self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.3) for f in flores], lag_ratio=0.4), run_time=2.5)
        n150 = T("150 flores  ·  50 de cada especie  ·  4 medidas de cada una", 30, color=AMARILLO).next_to(flores, DOWN, buff=0.7)
        with self.voz("Son ciento cincuenta flores, cincuenta de cada especie. Y de cada flor alguien midió cuatro cosas con una regla."):
            self.play(Write(n150))
        self.limpiar()
        flor = E("🌷", 160).shift(LEFT * 4.2 + UP * 0.6)
        med = VGroup(T("1. Largo del sépalo", 28), T("2. Ancho del sépalo", 28), T("3. Largo del pétalo", 28, color=AMARILLO), T("4. Ancho del pétalo", 28, color=AMARILLO)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(RIGHT * 0.3 + UP * 1.3)
        with self.voz("Las cuatro medidas son: el largo y el ancho del pétalo, y el largo y el ancho del sépalo. Todas en centímetros."):
            self.play(FadeIn(flor))
            self.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.2) for m in med], lag_ratio=0.3), run_time=2)
        fs = self.ficha("Pétalo y sépalo", "Pétalos: las hojitas de colores de la flor. Sépalos: las hojas de fuera, que la protegían cuando era capullo.", "🌱", VERDE).scale(0.7).move_to(RIGHT * 1.8 + DOWN * 1.3)
        with self.voz("Los pétalos son las hojitas de colores. Los sépalos son las hojas de fuera, las que protegían la flor cuando todavía estaba cerrada."):
            self.play(FadeIn(fs, shift=UP))
        self.limpiar()
        cab = ["sépalo L", "sépalo A", "pétalo L", "pétalo A", "especie"]
        filas_ = [["5.1", "3.5", "1.4", "0.2", "setosa"], ["6.4", "3.2", "4.5", "1.5", "versicolor"], ["6.3", "3.3", "6.0", "2.5", "virginica"], ["…", "…", "…", "…", "…"]]
        tabla = VGroup()
        for i, fila in enumerate([cab] + filas_):
            for j, v in enumerate(fila):
                c = AMARILLO if i == 0 else (VERDE if j == 4 else WHITE)
                tabla.add(T(v, 24 if i == 0 else 28, color=c).move_to(RIGHT * (j - 2) * 2.2 + UP * (1.8 - i * 0.7)))
        linea_t = Line(LEFT * 5.5, RIGHT * 5.5, color=GRIS).move_to(UP * 1.45)
        with self.voz("Así se ve el dataset: una tabla. Cada fila es una flor. Las cuatro primeras columnas son las características, y la última, la especie, es la etiqueta: la respuesta correcta."):
            self.play(FadeIn(tabla), Create(linea_t), run_time=2)
            self.play(*[Indicate(tabla[k], color=VERDE) for k in (9, 14, 19)])
        self.limpiar()
        rng = np.random.default_rng(3)
        esp = [((1.46, 0.17), (0.25, 0.10), ROJO), ((4.26, 0.47), (1.33, 0.20), MORADO), ((5.55, 0.55), (2.03, 0.27), AZUL)]
        ax4, et4 = plano((0, 7), (0, 2.8), w=7.2, h=4.4, xl="largo del pétalo (cm) →", yl="ancho del pétalo →")
        VGroup(ax4, et4).move_to(LEFT * 1.8 + UP * 0.3)
        nubes = VGroup()
        for (ml, sl), (ma, sa), c in esp:
            pts = [(float(np.clip(rng.normal(ml, sl), 0.3, 6.9)), float(np.clip(rng.normal(ma, sa), 0.05, 2.7))) for _ in range(30)]
            nubes.add(puntos(ax4, pts, c, 0.07))
        leyenda = VGroup(*[VGroup(Dot(color=c), T(n, 24, color=c)).arrange(RIGHT, buff=0.15) for n, c in [("setosa", ROJO), ("versicolor", MORADO), ("virginica", AZUL)]]).arrange(DOWN, aligned_edge=LEFT).move_to(RIGHT * 4.8 + UP * 1.6)
        with self.voz("Si dibujamos las flores usando el largo y el ancho del pétalo, pasa esto. Cada especie forma su propio montoncito."):
            self.play(Create(ax4), FadeIn(et4), FadeIn(leyenda))
            self.play(LaggedStart(*[LaggedStart(*[GrowFromCenter(p) for p in n], lag_ratio=0.03) for n in nubes], lag_ratio=0.5), run_time=3.5)
        with self.voz("Las setosas, en rojo, quedan solitas en una esquina: son facilísimas de reconocer. Pero las versicolor y las virginica se tocan un poco. Ahí es donde KNN puede equivocarse."):
            self.play(Indicate(nubes[0], color=ROJO, scale_factor=1.3))
            zona = Ellipse(width=1.8, height=1.0, color=AMARILLO, stroke_width=3).move_to(ax4.c2p(4.9, 1.7))
            self.play(Create(zona))
        self.limpiar()
        bar = VGroup(Rectangle(width=8, height=0.8, fill_color=AZUL, fill_opacity=0.85, stroke_width=0),
                     Rectangle(width=2, height=0.8, fill_color=ROJO, fill_opacity=0.85, stroke_width=0)).arrange(RIGHT, buff=0).shift(UP * 0.8)
        tb = VGroup(T("80% entrenamiento: 120 flores", 26).move_to(bar[0]), T("20% test: 30", 22).move_to(bar[1]))
        with self.voz("Antes de nada, se separan las flores en dos montones. El ochenta por ciento, ciento veinte flores, son los ejemplos que KNN guarda. El otro veinte por ciento, treinta flores, se esconden para el examen final, el test."):
            self.play(GrowFromEdge(bar[0], LEFT), GrowFromEdge(bar[1], LEFT), FadeIn(tb))
        est = VGroup(T("Estratificada: en los dos montones hay la misma proporción de cada especie", 26, color=AMARILLO),
                     T("Semilla 42: el reparto «al azar» sale siempre igual, para poder repetirlo", 26, color=VERDE)).arrange(DOWN, buff=0.35).next_to(bar, DOWN, buff=0.7)
        with self.voz("La práctica pide dos detalles. Partición estratificada: que en los dos montones haya la misma proporción de cada especie, como cortar un pastel de capas de arriba abajo, para que cada trozo tenga de todas las capas."):
            self.play(FadeIn(est[0], shift=UP * 0.2))
        with self.voz("Y semilla cuarenta y dos: el ordenador reparte al azar, pero con la misma semilla, el azar sale siempre igual. Así tú y tu profesor obtenéis los mismos resultados."):
            self.play(FadeIn(est[1], shift=UP * 0.2))
        self.limpiar()

        # ---------------- 7. EVALUACIÓN ----------------
        self.seccion(7, "¿Lo hace bien? Accuracy, precision, recall, F1")
        self.decir("Ya tenemos a KNN prediciendo flores. Ahora toca ponerle nota. Le hacemos el examen con las treinta flores de test, que no había visto nunca.")
        flores30 = VGroup(*[Square(0.42, stroke_width=0, fill_color=VERDE if i not in (11, 22, 26) else ROJO, fill_opacity=0.9) for i in range(30)]).arrange_in_grid(3, 10, buff=0.12).shift(UP * 1.0)
        ac = T("Accuracy = aciertos ÷ total = 27 ÷ 30 = 90%", 32, color=AMARILLO).next_to(flores30, DOWN, buff=0.6)
        with self.voz("Acierta veintisiete y falla tres. La nota más básica se llama accuracy, exactitud en español: aciertos entre total. Veintisiete entre treinta: un noventa por ciento."):
            self.play(LaggedStart(*[GrowFromCenter(s) for s in flores30], lag_ratio=0.03), run_time=2)
            self.play(Write(ac))
        self.limpiar()
        celdas, arriba, izq = matriz([[10, 0, 0], [0, 9, 1], [0, 2, 8]], ["setosa", "versicolor", "virginica"], lado=1.1)
        mg = VGroup(celdas, arriba, izq).move_to(LEFT * 1.6 + DOWN * 0.1)
        txr = T("lo que era de verdad ↓", 22, color=GRIS).next_to(izq, UP, buff=0.25).shift(LEFT * 0.4)
        txp = T("lo que dijo KNN →", 22, color=GRIS).next_to(arriba, UP, buff=0.15)
        with self.voz("Pero la accuracy no dice en qué se equivoca. Para eso está la matriz de confusión: una tabla que cuenta los aciertos y los líos."):
            self.play(FadeIn(celdas), FadeIn(arriba), FadeIn(izq), FadeIn(txr), FadeIn(txp))
        with self.voz("Cada fila es lo que la flor era de verdad. Cada columna es lo que dijo KNN. La diagonal verde son los aciertos: diez setosas, nueve versicolor y ocho virginica."):
            self.play(*[Indicate(celdas[k], color=VERDE) for k in (0, 4, 8)])
        with self.voz("Y fuera de la diagonal, los errores. Una versicolor que creyó virginica, y dos virginica que creyó versicolor. Justo las dos especies que se tocaban en el dibujo."):
            self.play(Indicate(celdas[5], color=ROJO, scale_factor=1.3))
            self.play(Indicate(celdas[7], color=ROJO, scale_factor=1.3))
        nota = T("¡las setosas, perfectas!", 26, color=VERDE).move_to(RIGHT * 4.2 + UP * 1.2)
        self.play(FadeIn(nota))
        self.wait(0.5)
        self.limpiar()

        self.decir("Ahora, tres palabras que suenan difíciles pero no lo son: precision, recall y F1. Te las explico pescando.")
        lago = Ellipse(width=6.5, height=3.6, fill_color="#1e3a8a", fill_opacity=0.6, stroke_color=AZUL).shift(LEFT * 2.8 + UP * 0.3)
        peces = VGroup(*[E("🐟", 42).move_to(lago.get_center() + np.array([x, y, 0])) for x, y in [(-2.2, 0.6), (-1.2, -0.9), (-0.3, 0.9), (0.6, -0.3), (1.4, 0.8), (2.2, -0.5), (-2.4, -0.6), (1.0, -1.2), (-0.8, 0.1), (2.4, 0.5)]])
        botas = VGroup(*[E("👢", 38).move_to(lago.get_center() + np.array([x, y, 0])) for x, y in [(0.2, 0.2), (1.8, 0.1), (-1.6, 1.0)]])
        with self.voz("Imagina un lago con diez peces y unas cuantas botas viejas tiradas en el fondo. Quieres pescar peces, no botas."):
            self.play(FadeIn(lago), LaggedStart(*[FadeIn(p) for p in [*peces, *botas]], lag_ratio=0.08), run_time=2)
        red = RoundedRectangle(corner_radius=0.4, width=3.4, height=2.8, color=AMARILLO, stroke_width=4).move_to(lago.get_center() + RIGHT * 1.15 + DOWN * 0.05)
        with self.voz("Echas la red y sacas esto: seis peces y dos botas. Ocho cosas en total."):
            self.play(Create(red))
        dentro_p = [peces[i] for i in (2, 3, 4, 5, 7, 9)]
        dentro_b = [botas[0], botas[1]]
        prec = VGroup(T("Precision", 32, color=AMARILLO, weight=BOLD), T("de lo que pesqué,", 24), T("¿cuánto era pez?", 24), T("6 ÷ 8 = 75%", 30, color=AMARILLO)).arrange(DOWN, buff=0.15).move_to(RIGHT * 4.3 + UP * 1.6)
        rec = VGroup(T("Recall", 32, color=VERDE, weight=BOLD), T("de todos los peces del lago,", 24), T("¿cuántos pesqué?", 24), T("6 ÷ 10 = 60%", 30, color=VERDE)).arrange(DOWN, buff=0.15).move_to(RIGHT * 4.3 + DOWN * 1.0)
        with self.voz("Precision: de todo lo que he sacado, ¿cuánto era pez de verdad? Seis de ocho. Un setenta y cinco por ciento. Las botas bajan la precision."):
            self.play(FadeIn(prec, shift=LEFT * 0.2))
            self.play(*[Indicate(b, color=ROJO) for b in dentro_b])
        with self.voz("Recall: de todos los peces que había en el lago, ¿cuántos he conseguido pescar? Seis de diez. Un sesenta por ciento. Los peces que se escapan bajan el recall."):
            self.play(FadeIn(rec, shift=LEFT * 0.2))
            self.play(*[Indicate(peces[i], color=VERDE) for i in (0, 1, 6, 8)])
        self.limpiar()
        f1f = self.ficha("F1", "Una sola nota que junta precision y recall. Solo es alta si las DOS son altas. Si una es mala, el F1 se hunde.", "🎯", MORADO).shift(UP * 1.4)
        f1c = T("F1 = 2 × P × R ÷ (P + R) = 2 × 0,75 × 0,60 ÷ 1,35 ≈ 0,67", 28, color=MORADO).shift(DOWN * 1.0)
        with self.voz("Y F1 junta las dos en una sola nota. Es una media especial, la media armónica, que castiga mucho si una de las dos es mala. Para sacar buen F1 tienes que ser bueno en las dos."):
            self.play(FadeIn(f1f, shift=UP))
        with self.voz("En nuestro ejemplo: dos por cero setenta y cinco por cero sesenta, entre uno coma treinta y cinco. Sale cero coma sesenta y siete."):
            self.play(Write(f1c), run_time=2)
        self.limpiar()
        celdas, arriba, izq = matriz([[10, 0, 0], [0, 9, 1], [0, 2, 8]], ["setosa", "versicolor", "virginica"], lado=0.95, size=26)
        mg = VGroup(celdas, arriba, izq).move_to(LEFT * 3.3 + DOWN * 0.1)
        self.play(FadeIn(mg))
        col = SurroundingRectangle(VGroup(celdas[1], celdas[4], celdas[7]), color=AMARILLO, buff=0.05)
        fil = SurroundingRectangle(VGroup(celdas[3], celdas[4], celdas[5]), color=VERDE, buff=0.05)
        pv_ = VGroup(T("Precision de versicolor:", 26, color=AMARILLO), T("dijo «versicolor» 11 veces, acertó 9", 24), T("9 ÷ 11 ≈ 82%", 28, color=AMARILLO)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(RIGHT * 2.8 + UP * 1.7)
        rv_ = VGroup(T("Recall de versicolor:", 26, color=VERDE), T("había 10 versicolor, encontró 9", 24), T("9 ÷ 10 = 90%", 28, color=VERDE)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(RIGHT * 2.8 + DOWN * 0.3)
        with self.voz("Con las flores es igual. La precision de versicolor se mira en su columna: dijo versicolor once veces, y acertó nueve. Ochenta y dos por ciento."):
            self.play(Create(col), FadeIn(pv_, shift=LEFT * 0.2))
        with self.voz("El recall de versicolor se mira en su fila: había diez versicolor de verdad, y encontró nueve. Noventa por ciento."):
            self.play(Create(fil), FadeIn(rv_, shift=LEFT * 0.2))
        self.limpiar()

        # ---------------- 8. PEREZOSO ----------------
        self.seccion(8, "El algoritmo perezoso: pros y contras")
        est1 = VGroup(E("😴", 100), T("No estudia nada:", 28, color=MORADO), T("solo guarda los apuntes", 28)).arrange(DOWN, buff=0.2).shift(LEFT * 3.5 + UP * 0.6)
        est2 = VGroup(E("📚", 100), T("En el examen, busca", 28, color=NARANJA), T("en TODOS los apuntes", 28), T("cada pregunta", 28)).arrange(DOWN, buff=0.2).shift(RIGHT * 3 + UP * 0.4)
        with self.voz("KNN tiene una cosa muy curiosa: no entrena. Es como un estudiante que no estudia nada. Solo guarda todos los apuntes en la mochila."):
            self.play(FadeIn(est1, shift=UP * 0.2))
        with self.voz("Y en el examen, para cada pregunta, se pone a buscar en todos los apuntes, uno por uno, los casos más parecidos. Por eso se dice que KNN es un algoritmo perezoso, en inglés lazy."):
            self.play(FadeIn(est2, shift=UP * 0.2))
        fl_ = self.ficha("Perezoso (lazy) / basado en instancias", "No aprende reglas: guarda los ejemplos tal cual y hace todo el trabajo cuando le preguntas.", "😴", MORADO).scale(0.7).to_edge(DOWN, buff=0.9)
        with self.voz("También lo llaman basado en instancias, porque instancia significa ejemplo: trabaja directamente con los ejemplos guardados. Entrenar es instantáneo; lo que cuesta es predecir."):
            self.play(FadeIn(fl_, shift=UP))
        self.limpiar()
        pros = self.lista([("👍", "Muy simple de entender y de programar"), ("👍", "No necesita entrenar"), ("👍", "Sirve para clasificar y para regresión")], size=28)
        contras = self.lista([("👎", "Lento al predecir con muchos datos"), ("👎", "Obligatorio escalar"), ("👎", "Sufre con muchas características")], size=28)
        VGroup(pros, contras).arrange(DOWN, aligned_edge=LEFT, buff=0.6).shift(UP * 0.4)
        with self.voz("Lo bueno: es simplísimo, no necesita entrenar, y sirve tanto para clasificar como para adivinar números."):
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in pros], lag_ratio=0.3))
        with self.voz("Lo malo: si tienes millones de datos, es lento, porque cada predicción calcula millones de distancias. Hay que escalar siempre. Y sufre cuando hay muchísimas características."):
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in contras], lag_ratio=0.3))
        self.limpiar()
        fm = self.ficha("Maldición de la dimensionalidad", "Con muchísimas medidas, todos los puntos quedan lejos de todos, y «el más cercano» ya no significa «el más parecido».", "🌌", ROJO)
        with self.voz("Esto último tiene un nombre de película: la maldición de la dimensionalidad. Dimensión es cada característica. Cuando hay cientos, el espacio se vuelve tan enorme que todos los puntos quedan lejísimos de todos, y los vecinos ya no se parecen de verdad."):
            self.play(FadeIn(fm, shift=UP))
        self.limpiar()

        # ---------------- 9. PRÁCTICA ----------------
        self.seccion(9, "La práctica: KNN desde cero y en 4 lenguajes")
        self.decir("Vamos con las prácticas. La primera es programar KNN desde cero en Python, sin librerías de machine learning: ni scikit-learn, ni pandas, ni NumPy. Solo Python normal.")
        fli = self.ficha("Librería", "Código que ya ha escrito otra persona y tú reutilizas. Como comprar la masa de pizza hecha en vez de hacerla.", "📦", NARANJA)
        with self.voz("Una librería es código que ya ha escrito otra persona y tú reutilizas. Como comprar la masa de pizza ya hecha. Aquí te piden hacer la masa tú mismo, para entender qué pasa por dentro."):
            self.play(FadeIn(fli, shift=UP))
        self.limpiar()
        lineas = [
            "def distancia_euclidea(a, b):",
            "    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))",
            "",
            "def obtener_vecinos(X, muestra, k):",
            "    d = [(distancia_euclidea(x, muestra), i) for i, x in enumerate(X)]",
            "    return sorted(d)[:k]",
            "",
            "def predecir_clase(etiquetas_vecinos):",
            "    return Counter(etiquetas_vecinos).most_common(1)[0][0]",
        ]
        c = codigo(lineas, 20).shift(UP * 0.6)
        filas = c[1]
        self.play(FadeIn(c))
        expl = [
            ([0, 1], "La primera función calcula la distancia euclídea: resta cada medida, la eleva al cuadrado, lo suma todo y hace la raíz. Lo mismo que hicimos con el triángulo."),
            ([3, 4, 5], "La segunda busca los vecinos: mide la distancia de la flor nueva a todas las flores guardadas, las ordena de menor a mayor, y se queda con las k primeras."),
            ([7, 8], "Y la tercera vota. Counter cuenta cuántas veces sale cada especie, y most common, la más común, se queda con la ganadora."),
        ]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[filas[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()
        pasos = self.lista([("✂️", "Separar 80% entrenamiento y 20% test"), ("🔁", "Para cada flor de test: vecinos → votar"),
                            ("🎯", "Con k = 5: accuracy y matriz de confusión"), ("🧪", "Probar k = 1, 3, 5 y 9 y explicar")], size=28)
        with self.voz("Luego, la función knn predecir lo junta todo: para cada flor del examen busca sus vecinos y vota. Con k igual a cinco calculas la accuracy y la matriz de confusión, programadas por ti. Y pruebas k igual a uno, tres, cinco y nueve, para explicar qué cambia."):
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in pasos], lag_ratio=0.5), run_time=4)
        self.limpiar()
        self.decir("La segunda práctica es distinta. El objetivo no es sacar la mejor nota: es hacer el mismo KNN con las mismas flores en cuatro lenguajes de programación, y comparar cómo es trabajar con cada uno.")
        langs = [("Python", "🐍", AZUL, "KNeighborsClassifier(n_neighbors=5)", "scikit-learn · Colab"),
                 ("R", "📊", MORADO, "knn(train, test, cl, k = 5)", "paquete class · RStudio"),
                 ("Julia", "🔬", VERDE, "KNNClassifier(K = 5)", "MLJ.jl · Pluto"),
                 ("Java", "☕", NARANJA, "IBk knn = new IBk(5);", "Weka · Maven")]
        tarjetas = VGroup()
        for n, em, col_, cod, lib in langs:
            cab_ = VGroup(E(em, 46), T(n, 32, color=col_, weight=BOLD)).arrange(RIGHT, buff=0.25)
            cd = Text(cod, font=MONO, font_size=18, color="#e2e8f0")
            lb = T(lib, 20, color=GRIS)
            cont = VGroup(cab_, cd, lb).arrange(DOWN, buff=0.22)
            caja = RoundedRectangle(corner_radius=0.2, width=5.9, height=2.0, stroke_color=col_, fill_color="#1e293b", fill_opacity=1).move_to(cont)
            tarjetas.add(VGroup(caja, cont))
        tarjetas.arrange_in_grid(2, 2, buff=(0.4, 0.35)).shift(UP * 0.45)
        with self.voz("Python, el más usado en inteligencia artificial, con la librería scikit-learn. Es ideal para hacer un prototipo rápido."):
            self.play(FadeIn(tarjetas[0], shift=UP * 0.2))
        with self.voz("R, el lenguaje de los estadísticos, muy bueno para análisis y gráficos."):
            self.play(FadeIn(tarjetas[1], shift=UP * 0.2))
        with self.voz("Julia, un lenguaje moderno y muy rápido para cálculo científico. La primera vez que ejecutas tarda, porque compila, pero luego vuela."):
            self.play(FadeIn(tarjetas[2], shift=UP * 0.2))
        with self.voz("Y Java con Weka. En Weka, KNN se llama IBk, que viene de instance based, basado en instancias: el algoritmo perezoso. Encaja en empresas que ya trabajan con Java."):
            self.play(FadeIn(tarjetas[3], shift=UP * 0.2))
        self.limpiar()
        cond = self.lista([("🌸", "El mismo dataset: Iris completo"), ("✂️", "80% / 20% estratificado, semilla 42"),
                           ("⚖️", "Escalar antes de KNN"), ("5️⃣", "Empezar con k = 5"),
                           ("📋", "Accuracy + matriz de confusión + un gráfico"), ("🏷️", "Apuntar las versiones de todo")], size=26, buff=0.25)
        cond.shift(UP * 0.4)
        with self.voz("Para que la comparación sea justa, los cuatro tienen que cumplir las mismas condiciones: mismo dataset, mismo reparto ochenta veinte con semilla cuarenta y dos, escalar, k igual a cinco, accuracy, matriz de confusión y un gráfico. Y apuntar qué versión de cada programa has usado."):
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in cond], lag_ratio=0.3), run_time=4)
        self.decir("Al final haces una tabla comparando los cuatro y razonas cuál elegirías para cada caso. No hay una respuesta única: lo que valoran es que lo justifiques.")
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "KNN: mira los K ejemplos más parecidos y vota (o hace la media)",
            "Supervisado y perezoso: no entrena, guarda los ejemplos",
            "Euclídea = línea recta (Pitágoras) · Manhattan = por las calles",
            "K pequeño = nervioso (overfitting) · K enorme = vago (underfitting)",
            "K impar con 2 clases; elegir K probando en validación",
            "Escalar es OBLIGATORIO: si no, el sueldo aplasta a la edad",
            "Iris: 150 flores, 3 especies, 4 medidas",
            "Accuracy = aciertos ÷ total · Matriz de confusión: diagonal = aciertos",
            "Precision: lo que pesqué, ¿era pez? · Recall: ¿cuántos peces pesqué?",
            "F1 junta las dos · Mismo KNN en Python, R, Julia y Java",
        ])
        with self.voz("Resumen. KNN mira a los K vecinos más parecidos y hace lo que diga la mayoría. No entrena: es perezoso."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:2]], lag_ratio=0.4))
        with self.voz("Mide el parecido con la distancia euclídea, en línea recta, o Manhattan, por las calles. La K se elige probando: ni muy pequeña ni muy grande."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[2:5]], lag_ratio=0.4))
        with self.voz("Siempre hay que escalar. El dataset de las prácticas es Iris: tres especies de flores con cuatro medidas."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[5:7]], lag_ratio=0.4))
        with self.voz("Y para ponerle nota: accuracy, la matriz de confusión, precision, recall y F1. Y en la práctica, el mismo KNN en cuatro lenguajes."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[7:]], lag_ratio=0.4))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("🏘️", 120), T("¡Ya sabes cómo piensa KNN!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Ahora ya sabes lo que hace KNN por dentro y puedes enfrentarte a las prácticas. Si algo se te ha escapado, vuelve a esa parte. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
