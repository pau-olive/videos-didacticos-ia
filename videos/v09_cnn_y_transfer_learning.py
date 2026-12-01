from base import *


def codigo(lineas, size=24, ancho=12.6, alto=5.2):
    filas = VGroup(*[Text(l if l else " ", font=MONO, font_size=size, color="#e2e8f0") for l in lineas])
    filas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    caja = RoundedRectangle(corner_radius=0.2, width=filas.width + 0.6, height=filas.height + 0.5,
                            fill_color="#020617", fill_opacity=1, stroke_color=GRIS, stroke_width=1.5).move_to(filas)
    g = VGroup(caja, filas)
    if g.width > ancho:
        g.scale_to_fit_width(ancho)
    if g.height > alto:
        g.scale_to_fit_height(alto)
    return g


def marca(fila, color=AMARILLO):
    return SurroundingRectangle(fila, color=color, buff=0.08, stroke_width=3)


def rejilla(vals, lado=0.6, size=24, relleno=None, texto=True):
    """Cuadrícula de números: devuelve VGroup de celdas VGroup(cuadro, número); índice = fila*columnas + columna."""
    g = VGroup()
    n, m = len(vals), len(vals[0])
    for i in range(n):
        for j in range(m):
            v = vals[i][j]
            fill = relleno(v) if relleno else "#1e293b"
            sq = Square(lado, stroke_width=1.5, stroke_color="#475569", fill_color=fill, fill_opacity=1)
            sq.move_to(RIGHT * (j - (m - 1) / 2) * lado + DOWN * (i - (n - 1) / 2) * lado)
            cel = VGroup(sq)
            if texto:
                claro = isinstance(fill, str) and fill in ("#e2e8f0", AMARILLO)
                cel.add(T(str(v), size, color=BLACK if claro else WHITE).move_to(sq))
            g.add(cel)
    return g


def capas_modelo(n=12, ancho=0.32, alto=2.2, buff=0.12):
    """Dibujo de una red grande vista de lado: fila de rectángulos (capas)."""
    cs = VGroup()
    for k in range(n):
        h = alto * (1 - 0.45 * k / n)
        cs.add(RoundedRectangle(corner_radius=0.06, width=ancho, height=h, stroke_color=AZUL, stroke_width=2,
                                fill_color=AZUL, fill_opacity=0.35))
    return cs.arrange(RIGHT, buff=buff)


class Video(Clase):
    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("MP3 · Programació d'IA  ·  Vídeo de repaso", "Redes convolucionales (CNN) y Transfer Learning", "🖼️")
        self.decir("Hola Pau. Este vídeo es la continuación del de redes neuronales. Ahora vamos a ver cómo una red aprende a reconocer fotos de verdad, en color: aviones, gatos, barcos.")
        self.decir("Es lo que pide la práctica cinco. Como siempre, cada palabra rara la explicamos con un ejemplo de la vida normal.")
        self.limpiar()

        mapa = self.lista([
            ("🤔", "1. Por qué una red normal no basta para fotos"),
            ("🔍", "2. La convolución: una lupa que busca bordes"),
            ("📐", "3. Pooling, flatten y cómo «ve» una CNN"),
            ("🐸", "4. El dataset CIFAR-10"),
            ("🧱", "5. Experimento 1: CNN desde cero"),
            ("🪞", "6. Experimento 2: data augmentation"),
            ("🚲", "7. Experimentos 3 y 4: transfer learning y fine-tuning"),
            ("🏆", "8. Comparar los cuatro y elegir"),
        ], size=27, buff=0.24)
        with self.voz("Este es el plan. Ocho pasos. Primero entendemos las piezas, y luego hacemos los cuatro experimentos de la práctica."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.15), run_time=3)
        self.limpiar()

        # ---------------- 1. POR QUÉ NO BASTA ----------------
        s = self.seccion(1, "Por qué una red normal no basta para fotos")
        self.decir("Recuerda: para el ordenador, una imagen es una tabla de números, un número por cada píxel. En el vídeo anterior las fotos eran en blanco y negro. Pero ahora son en color.")
        colores = ["#ef4444", "#f97316", "#22c55e", "#3b82f6", "#a855f7", "#eab308", "#ec4899", "#14b8a6",
                   "#f97316", "#22c55e", "#3b82f6", "#ef4444", "#eab308", "#14b8a6", "#a855f7", "#ec4899"]
        foto = VGroup(*[Square(0.55, stroke_width=1, stroke_color="#0f172a", fill_color=c, fill_opacity=1) for c in colores]).arrange_in_grid(4, 4, buff=0)
        foto.move_to(LEFT * 4 + UP * 0.4)
        tf = T("un píxel de color", 24, color=GRIS).next_to(foto, DOWN, buff=0.3)
        with self.voz("Aquí tienes una foto en color muy pequeñita, de cuatro por cuatro píxeles. ¿Cómo se guarda un color con números?"):
            self.play(LaggedStart(*[FadeIn(q, scale=0.6) for q in foto], lag_ratio=0.04), run_time=1.5)
        canales = VGroup()
        for k, (c, nombre) in enumerate([(ROJO, "Rojo (R)"), (VERDE, "Verde (G)"), (AZUL, "Azul (B)")]):
            vals = [[(37 * (i * 4 + j) + 91 * k) % 256 for j in range(4)] for i in range(4)]
            r = rejilla(vals, 0.5, 15, relleno=lambda v, c=c: c)
            for cel in r:
                cel[0].set_fill(c, opacity=0.25 + 0.6 * int(cel[1].text) / 255)
            canales.add(VGroup(r, T(nombre, 24, color=c).next_to(r, DOWN, buff=0.2)))
        canales.arrange(RIGHT, buff=0.5).move_to(RIGHT * 2.2 + UP * 0.2)
        with self.voz("Truco: cada color se forma mezclando tres luces. Rojo, verde y azul. En inglés, RGB. Así que una foto en color son en realidad tres tablas de números, una por cada color, puestas una encima de otra."):
            self.play(*[TransformFromCopy(foto, c[0]) for c in canales], run_time=2)
            self.play(LaggedStart(*[FadeIn(c[1]) for c in canales], lag_ratio=0.3))
        self.limpiar()
        f1 = self.ficha("Canal (RGB)", "Cada una de las tres tablas de una foto en color: la de rojo, la de verde y la de azul. Una foto de 32×32 en color son 32×32×3 números.", "🎨", ROJO)
        with self.voz("A cada una de esas tres tablas se le llama canal. Una foto en color tiene tres canales. Una en blanco y negro, solo uno."):
            self.play(FadeIn(f1, shift=UP))
        self.limpiar()

        t1 = T("Problema 1: al aplanar, los vecinos se separan", 32, color=AMARILLO).to_edge(UP, buff=1.0)
        grid = VGroup(*[Square(0.5, stroke_width=1, stroke_color="#334155", fill_color="#1e293b", fill_opacity=1) for _ in range(16)]).arrange_in_grid(4, 4, buff=0)
        grid.shift(UP * 0.3)
        for k in (1, 5):
            grid[k].set_fill(AMARILLO, opacity=1)
        with self.voz("Una red normal, la densa del vídeo anterior, tiene dos problemas con las fotos. El primero: hay que aplanar la imagen en una tira. Mira estos dos píxeles amarillos. En la foto están pegados, uno encima del otro."):
            self.play(Write(t1), FadeIn(grid))
            self.play(Indicate(VGroup(grid[1], grid[5]), color=AMARILLO))
        tira = grid.copy().arrange(RIGHT, buff=0).shift(DOWN * 1.2)
        tira.move_to(DOWN * 1.2)
        with self.voz("Pero al aplanar, quedan lejos el uno del otro. La red ya no sabe quién estaba al lado de quién. Y en una foto, eso es lo más importante: un ojo es un grupito de píxeles juntos."):
            self.play(Transform(grid, tira), run_time=2.5)
            dist = DoubleArrow(grid[1].get_top(), grid[5].get_top(), buff=0, color=ROJO, stroke_width=3).shift(UP * 0.35)
            self.play(GrowFromCenter(dist))
        self.limpiar()
        t2 = T("Problema 2: demasiados pesos", 32, color=AMARILLO).to_edge(UP, buff=1.0)
        cuentas = VGroup(T("Foto de 224 × 224 en color", 32),
                         T("= 224 × 224 × 3 = 150.528 números", 32, color=AZUL),
                         T("× 1.000 neuronas en la primera capa", 32),
                         T("= ¡150 millones de pesos!", 40, color=ROJO, weight=BOLD)).arrange(DOWN, buff=0.35).shift(DOWN * 0.1)
        with self.voz("El segundo problema: una foto normal, de doscientos veinticuatro por doscientos veinticuatro píxeles en color, son ciento cincuenta mil números."):
            self.play(Write(t2), FadeIn(cuentas[0]))
            self.play(Write(cuentas[1]))
        with self.voz("Si cada número se conecta con mil neuronas, salen ciento cincuenta millones de pesos solo en la primera capa. Es muchísimo: tardaría una eternidad y memorizaría todo."):
            self.play(Write(cuentas[2]))
            self.play(FadeIn(cuentas[3], scale=1.4))
        self.limpiar()
        lupa = E("🔍", 120).shift(LEFT * 4.5)
        f2 = self.ficha("CNN (red convolucional)", "Una red para imágenes que mira la foto por trocitos, con una lupa pequeña que va pasando por encima buscando bordes y formas.", "🖼️", MORADO).scale(0.85).shift(RIGHT * 1.3)
        with self.voz("La solución es la red convolucional, en inglés CNN. En vez de mirar toda la foto de golpe, la mira por trocitos pequeños, con una lupa que va pasando por encima. Así respeta quién está al lado de quién, y necesita muchísimos menos pesos."):
            self.play(FadeIn(lupa, scale=0.5))
            self.play(lupa.animate.shift(RIGHT * 0.6 + UP * 0.5), run_time=0.6)
            self.play(lupa.animate.shift(DOWN * 1), run_time=0.6)
            self.play(FadeIn(f2, shift=LEFT))
        self.limpiar()

        # ---------------- 2. CONVOLUCIÓN ----------------
        s = self.seccion(2, "La convolución: una lupa que busca bordes")
        self.decir("Vamos a ver cómo funciona esa lupa, con números de verdad. Esta es la pieza clave de todo el vídeo, así que vamos despacio.")
        img = [[0, 0, 0, 1, 1, 1] for _ in range(6)]
        entrada = rejilla(img, 0.58, 24, relleno=lambda v: "#e2e8f0" if v else "#1e293b").move_to(LEFT * 4.2 + UP * 0.1)
        te = T("imagen (6×6)", 24, color=GRIS).next_to(entrada, UP, buff=0.2)
        with self.voz("A la izquierda, una imagen de seis por seis. Cero es oscuro y uno es claro. La mitad izquierda es oscura y la derecha clara. Justo en medio hay un borde: el sitio donde cambia el color."):
            self.play(FadeIn(entrada), FadeIn(te))
            linea = DashedLine(entrada[2].get_corner(UR) + UP * 0.1, entrada[32].get_corner(DR) + DOWN * 0.1, color=ROJO, stroke_width=4)
            self.play(Create(linea))
        self.play(FadeOut(linea))
        kern = rejilla([[-1, 0, 1]] * 3, 0.55, 24, relleno=lambda v: {-1: "#7f1d1d", 0: "#334155", 1: "#14532d"}[v]).move_to(UP * 0.6)
        tk = T("filtro 3×3", 24, color=AMARILLO).next_to(kern, UP, buff=0.2)
        with self.voz("En el centro está la lupa. Se llama filtro, o kernel. Es una tablita de tres por tres con unos números. Este filtro en concreto tiene menos uno a la izquierda y uno a la derecha."):
            self.play(FadeIn(kern, shift=DOWN), Write(tk))
        fk = self.ficha("Filtro o kernel", "Una tablita pequeña de números (por ejemplo 3×3) que se pasa por toda la foto buscando un patrón concreto.", "🔍", AMARILLO).scale(0.62).to_edge(DOWN, buff=0.95)
        with self.voz("Filtro y kernel significan lo mismo. Cada filtro busca un patrón concreto. Este busca bordes verticales: sitios donde la izquierda es oscura y la derecha clara."):
            self.play(FadeIn(fk, shift=UP))
        self.play(FadeOut(fk))
        salida_vals = [[0, 3, 3, 0] for _ in range(4)]
        salida = rejilla(salida_vals, 0.58, 24).move_to(RIGHT * 4.3 + UP * 0.1)
        for cel in salida:
            cel[1].set_opacity(0)
        ts = T("resultado (4×4)", 24, color=GRIS).next_to(salida, UP, buff=0.2)
        self.play(FadeIn(salida), FadeIn(ts))
        ventana = Square(0.58 * 3, color=AMARILLO, stroke_width=6).move_to(entrada[7])
        calc = T("(−1×0 + 0×0 + 1×0) × 3 filas = 0", 26).move_to(DOWN * 1.9)
        with self.voz("Ahora ponemos el filtro encima de la esquina de la imagen, en este cuadro amarillo. Multiplicamos cada número de la imagen por el número del filtro que tiene encima, y lo sumamos todo. Aquí todo es cero, así que sale cero."):
            self.play(Create(ventana))
            self.play(Write(calc))
            self.play(salida[0][1].animate.set_opacity(1), salida[0][0].animate.set_fill("#1e293b"))
        calc2 = T("(−1×0 + 0×0 + 1×1) × 3 filas = 3", 26).move_to(DOWN * 1.9)
        with self.voz("Ahora deslizamos el filtro un cuadradito a la derecha. Ahora, debajo del uno del filtro hay píxeles claros. Menos uno por cero, más cero por cero, más uno por uno: uno en cada fila. Tres filas: tres."):
            self.play(ventana.animate.move_to(entrada[8]))
            self.play(Transform(calc, calc2))
            self.play(salida[1][1].animate.set_opacity(1), salida[1][0].animate.set_fill(AMARILLO, opacity=0.7))
        with self.voz("Y así seguimos, cuadradito a cuadradito, por toda la imagen, como quien lee un libro: de izquierda a derecha y de arriba abajo. Cada posición da un número."):
            self.play(FadeOut(calc))
            for k in range(2, 16):
                i, j = divmod(k, 4)
                self.play(ventana.animate.move_to(entrada[(i + 1) * 6 + j + 1]), run_time=0.25)
                col = AMARILLO if salida_vals[i][j] else "#1e293b"
                self.play(salida[k][1].animate.set_opacity(1), salida[k][0].animate.set_fill(col, opacity=0.7 if salida_vals[i][j] else 1), run_time=0.15)
        with self.voz("¡Mira el resultado! Los números grandes, los treses, aparecen justo donde estaba el borde. El filtro ha encontrado el borde vertical. Esta operación de deslizar y multiplicar se llama convolución."):
            self.play(FadeOut(ventana))
            self.play(Indicate(VGroup(*[salida[i * 4 + j] for i in range(4) for j in (1, 2)]), color=AMARILLO, scale_factor=1.1))
        self.limpiar()
        f1 = self.ficha("Mapa de características", "La tabla que sale de pasar un filtro. Se ilumina donde está el patrón que busca ese filtro (aquí, el borde).", "🗺️", VERDE).shift(UP * 1.5)
        f2 = self.ficha("Convolución (Conv2D)", "Deslizar el filtro por toda la imagen multiplicando y sumando. En Keras se escribe Conv2D.", "🔄", AZUL).shift(DOWN * 1.4)
        with self.voz("A la tabla que sale se le llama mapa de características. Es como un mapa del tesoro que marca dónde está lo que busca el filtro."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y a la operación entera, convolución. En el código la verás como Conv2D. El dos de significa que se mueve en dos direcciones: a lo ancho y a lo alto."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        filtros = VGroup(*[VGroup(E(e, 60), T(t, 24)).arrange(DOWN, buff=0.2) for e, t in
                           [("↕️", "bordes verticales"), ("↔️", "bordes horizontales"), ("↘️", "diagonales"), ("🟠", "manchas de color")]]).arrange(RIGHT, buff=0.8).shift(UP * 0.6)
        with self.voz("Una capa convolucional no tiene un solo filtro: tiene muchos, por ejemplo treinta y dos. Cada uno busca una cosa distinta: bordes verticales, horizontales, diagonales, manchas de color."):
            self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.3) for f in filtros], lag_ratio=0.3), run_time=2.5)
        nota = T("¡Los números de los filtros NO los pone nadie: la red los APRENDE!", 28, color=AMARILLO).move_to(DOWN * 1.4)
        with self.voz("Y lo más bonito: los números de los filtros no los escribe ninguna persona. Son los pesos de la red, y los aprende ella sola entrenando, igual que aprendía los pesos en el vídeo anterior."):
            self.play(Write(nota))
        self.limpiar()

        # stride y padding
        self.decir("Dos palabras más que salen en la práctica: stride y padding. Son dos ajustes de la lupa.")
        peq = rejilla([[0] * 6 for _ in range(6)], 0.45, 14, texto=False).move_to(LEFT * 3.5 + UP * 0.3)
        v1 = Square(0.45 * 3, color=AMARILLO, stroke_width=5).move_to(peq[7])
        ts1 = T("stride = 1", 28, color=AMARILLO).next_to(peq, UP, buff=0.25)
        peq2 = peq.copy().move_to(RIGHT * 3.5 + UP * 0.3)
        v2 = Square(0.45 * 3, color=NARANJA, stroke_width=5).move_to(peq2[7])
        ts2 = T("stride = 2", 28, color=NARANJA).next_to(peq2, UP, buff=0.25)
        with self.voz("Stride significa paso: cuántos cuadraditos salta la lupa cada vez. Con paso uno va de uno en uno. Con paso dos, salta de dos en dos, y el resultado sale más pequeño."):
            self.play(FadeIn(peq), FadeIn(peq2), Write(ts1), Write(ts2), Create(v1), Create(v2))
            for _ in range(2):
                self.play(v1.animate.shift(RIGHT * 0.45), v2.animate.shift(RIGHT * 0.9), run_time=0.6)
                self.play(v1.animate.shift(RIGHT * 0.45), v2.animate.move_to(peq2[19]), run_time=0.6)
                self.play(v1.animate.move_to(peq[7]), v2.animate.move_to(peq2[7]), run_time=0.4)
        self.limpiar()
        base_g = rejilla([[5] * 4 for _ in range(4)], 0.6, 22, relleno=lambda v: "#1e40af").move_to(UP * 0.3)
        anillo = VGroup()
        for i in range(-1, 5):
            for j in range(-1, 5):
                if i in (-1, 4) or j in (-1, 4):
                    sq = DashedVMobject(Square(0.6, color=GRIS, stroke_width=2), num_dashes=8)
                    sq.move_to(base_g[0].get_center() + RIGHT * j * 0.6 + DOWN * i * 0.6)
                    anillo.add(VGroup(sq, T("0", 22, color=GRIS).move_to(sq)))
        tp = T("padding = 'same'", 30, color=VERDE).to_edge(UP, buff=1.0)
        with self.voz("Padding significa relleno. Cuando la lupa llega al borde de la foto, se sale. La solución es poner un marco de ceros alrededor, como el paspartú de un cuadro. Así el resultado mide lo mismo que la imagen, y los bordes no se pierden. En Keras se escribe padding igual a same, que significa igual."):
            self.play(FadeIn(base_g), Write(tp))
            self.play(LaggedStart(*[FadeIn(a, scale=0.5) for a in anillo], lag_ratio=0.03), run_time=2)
        self.limpiar()

        # ---------------- 3. POOLING, FLATTEN ----------------
        s = self.seccion(3, "Pooling, flatten y cómo «ve» una CNN")
        vals = [[1, 3, 2, 0], [5, 2, 1, 1], [0, 1, 7, 2], [2, 4, 3, 6]]
        cols4 = [AZUL, VERDE, NARANJA, MORADO]
        zona = lambda i, j: (i // 2) * 2 + (j // 2)
        pg = rejilla(vals, 0.75, 30).move_to(LEFT * 3.3 + UP * 0.2)
        with self.voz("Después de la convolución viene el pooling. Pooling es hacer la imagen más pequeña quedándote solo con lo importante. Mira esta tabla de cuatro por cuatro."):
            self.play(FadeIn(pg))
        with self.voz("La partimos en trozos de dos por dos. Cuatro trozos, cada uno de un color."):
            self.play(*[pg[i * 4 + j][0].animate.set_fill(cols4[zona(i, j)], opacity=0.45) for i in range(4) for j in range(4)])
        out = rejilla([[5, 2], [4, 7]], 0.75, 30).move_to(RIGHT * 3.3 + UP * 0.2)
        for k, cel in enumerate(out):
            cel[0].set_fill(cols4[k], opacity=0.7)
        fl = Arrow(pg.get_right(), out.get_left(), buff=0.4, color=GRIS)
        with self.voz("Y de cada trozo nos quedamos solo con el número más grande. Del azul, el cinco. Del verde, el dos. Del naranja, el cuatro. Y del morado, el siete. Esto se llama max pooling: pooling del máximo."):
            self.play(GrowArrow(fl))
            maxpos = [(1, 0), (0, 2), (3, 1), (2, 2)]
            for k, (i, j) in enumerate(maxpos):
                self.play(Indicate(pg[i * 4 + j], color=AMARILLO, scale_factor=1.3), run_time=0.6)
                self.play(TransformFromCopy(pg[i * 4 + j], out[k]), run_time=0.6)
        fp = self.ficha("Pooling (MaxPooling2D)", "Encoger la tabla quedándote con el valor más grande de cada trozo de 2×2. Es como hacer un resumen: menos datos, lo importante se queda.", "📐", NARANJA).scale(0.62).to_edge(DOWN, buff=0.95)
        with self.voz("¿Para qué sirve? La tabla queda cuatro veces más pequeña, así que hay muchas menos cuentas. Y si el gato se mueve un poquito en la foto, el resultado casi no cambia. Es como hacer un resumen de un libro: menos páginas, pero con lo importante."):
            self.play(FadeIn(fp, shift=UP))
        self.limpiar()

        # bloque completo
        piezas = [("Foto", GRIS), ("Conv2D", AZUL), ("ReLU", VERDE), ("Pooling", NARANJA), ("Conv2D", AZUL), ("Pooling", NARANJA), ("Flatten", MORADO), ("Dense", AMARILLO)]
        cajas = VGroup()
        for txt, c in piezas:
            t = T(txt, 22, color=c)
            r = RoundedRectangle(corner_radius=0.15, width=t.width + 0.35, height=0.8, stroke_color=c, fill_color="#1e293b", fill_opacity=1)
            cajas.add(VGroup(r, t.move_to(r)))
        cajas.arrange(RIGHT, buff=0.35).move_to(UP * 0.8)
        if cajas.width > 13:
            cajas.scale_to_fit_width(13)
        flechas = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.03, stroke_width=3, max_tip_length_to_length_ratio=0.4) for a, b in zip(cajas[:-1], cajas[1:])])
        with self.voz("Una CNN pone estas piezas en fila. Convolución, que busca patrones. ReLU, la que apaga los negativos. Pooling, que encoge. Y otra vez: convolución, pooling. Varias veces."):
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in cajas[:6]], lag_ratio=0.3), Create(flechas[:5]), run_time=3.5)
        ff = self.ficha("Flatten (aplanar)", "Convertir las tablas finales en una sola tira de números, para dárselas a las capas densas que deciden la clase.", "📏", MORADO).scale(0.62).to_edge(DOWN, buff=0.95)
        with self.voz("Al final, el flatten aplana las tablas en una tira, como en el vídeo anterior. Y unas capas densas, con softmax al final, deciden: avión, gato o barco. La diferencia es que ahora la tira ya no son píxeles sueltos, sino patrones encontrados."):
            self.play(FadeIn(cajas[6:]), Create(flechas[5:]))
            self.play(FadeIn(ff, shift=UP))
        self.limpiar()

        # jerarquía
        self.decir("¿Y qué ve cada capa? Esto es precioso. Cuanto más adentro, más complicado es lo que reconoce.")
        p1 = VGroup(Line(LEFT * 0.4, RIGHT * 0.4), Line(UP * 0.4, DOWN * 0.4).shift(RIGHT * 0.9), Line(LEFT * 0.3 + DOWN * 0.3, RIGHT * 0.3 + UP * 0.3).shift(DOWN * 0.9),
                    Line(LEFT * 0.4, RIGHT * 0.4).rotate(-PI / 4).shift(DOWN * 0.9 + RIGHT * 0.9)).set_stroke(AZUL, 6)
        p2 = VGroup(Circle(0.35, color=VERDE, stroke_width=6), Triangle(color=VERDE, stroke_width=6).scale(0.4).shift(RIGHT * 0.95),
                    Square(0.6, color=VERDE, stroke_width=6).shift(DOWN * 0.95), Arc(0.4, 0, PI, color=VERDE, stroke_width=6).shift(DOWN * 0.95 + RIGHT * 0.95))
        p3 = VGroup(E("🐱", 70), E("✈️", 70).shift(RIGHT * 1), E("🚗", 70).shift(DOWN * 1), E("🐸", 70).shift(DOWN * 1 + RIGHT * 1))
        paneles = VGroup()
        for p, txt, c in [(p1, "Primeras capas:\nbordes y líneas", AZUL), (p2, "Capas del medio:\nformas", VERDE), (p3, "Últimas capas:\nobjetos", AMARILLO)]:
            p.move_to(ORIGIN)
            paneles.add(VGroup(p, T(txt, 24, color=c).next_to(p, DOWN, buff=0.35)))
        paneles.arrange(RIGHT, buff=1.6).shift(UP * 0.4)
        fls = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.3, color=GRIS) for a, b in zip(paneles[:-1], paneles[1:])])
        with self.voz("Las primeras capas ven cosas muy simples: rayitas y bordes, como el que hemos encontrado antes. Las del medio juntan esas rayitas y ven formas: círculos, esquinas, triángulos. Y las últimas juntan formas y reconocen objetos enteros: una oreja de gato, una rueda, un ala."):
            self.play(FadeIn(paneles[0], shift=UP * 0.3))
            self.play(GrowArrow(fls[0]), FadeIn(paneles[1], shift=UP * 0.3))
            self.play(GrowArrow(fls[1]), FadeIn(paneles[2], shift=UP * 0.3))
        nota = T("Por eso cada vez se ponen más filtros: 32 → 64 → 128", 28, color=AMARILLO).move_to(DOWN * 2.0)
        with self.voz("Por eso, normalmente, cada capa tiene más filtros que la anterior: treinta y dos, sesenta y cuatro, ciento veintiocho. Hay pocas clases de rayitas, pero muchísimas formas y objetos distintos. Esa es una de las preguntas de la práctica."):
            self.play(Write(nota))
        self.limpiar()
        fb = self.ficha("BatchNormalization", "Una capa que «ordena» los números entre capa y capa para que no se disparen. Así la red entrena más estable y rápida.", "⚖️", AZUL)
        with self.voz("Una capa más que verás en el código: BatchNormalization, normalización por lotes. Es como cuando en la cocina vas probando y corrigiendo la sal: entre capa y capa, coloca los números en una escala tranquila para que no se disparen. Así entrena más estable."):
            self.play(FadeIn(fb, shift=UP))
        self.limpiar()

        # ---------------- 4. CIFAR-10 ----------------
        s = self.seccion(4, "El dataset CIFAR-10")
        clases = [("✈️", "avión"), ("🚗", "coche"), ("🐦", "pájaro"), ("🐱", "gato"), ("🦌", "ciervo"),
                  ("🐶", "perro"), ("🐸", "rana"), ("🐴", "caballo"), ("🚢", "barco"), ("🚚", "camión")]
        cg = VGroup(*[VGroup(E(e, 70), T(n, 24)).arrange(DOWN, buff=0.15) for e, n in clases]).arrange_in_grid(2, 5, buff=(0.8, 0.5)).shift(UP * 0.5)
        with self.voz("En la práctica se usa un dataset que se llama CIFAR-diez. Son fotos pequeñas en color de diez clases: avión, coche, pájaro, gato, ciervo, perro, rana, caballo, barco y camión."):
            self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in cg], lag_ratio=0.15), run_time=3.5)
        datos = T("60.000 fotos · 32 × 32 píxeles · 3 canales (RGB) · 10 clases", 28, color=AMARILLO).move_to(DOWN * 1.9)
        with self.voz("En total hay sesenta mil fotos: cincuenta mil para entrenar y diez mil para el examen. Cada una mide treinta y dos por treinta y dos píxeles, con tres canales de color."):
            self.play(Write(datos))
        self.limpiar()
        izq = VGroup(T("MNIST", 36, color=AZUL, weight=BOLD), T("blanco y negro (1 canal)", 26), T("números centrados", 26), T("fondo limpio", 26), T("~98% fácil", 26, color=VERDE)).arrange(DOWN, buff=0.3).shift(LEFT * 3.3 + UP * 0.3)
        der = VGroup(T("CIFAR-10", 36, color=NARANJA, weight=BOLD), T("color (3 canales)", 26), T("objetos en cualquier postura", 26), T("fondos variados", 26), T("mucho más difícil", 26, color=ROJO)).arrange(DOWN, buff=0.3).shift(RIGHT * 3.3 + UP * 0.3)
        with self.voz("La práctica pregunta en qué se diferencia de MNIST, los números escritos a mano. MNIST es blanco y negro, con el número siempre en el centro y el fondo limpio. CIFAR es en color, con el objeto en cualquier postura, de lejos, de cerca, con fondos distintos. Es mucho más difícil."):
            self.play(FadeIn(izq, shift=RIGHT * 0.3))
            self.play(FadeIn(der, shift=LEFT * 0.3))
        conf = VGroup(E("🐱", 60), T("≈", 40, color=ROJO), E("🐶", 60)).arrange(RIGHT, buff=0.3).move_to(DOWN * 2.0)
        with self.voz("Y en treinta y dos por treinta y dos píxeles, un gato y un perro se parecen muchísimo. Son la pareja que más confunde la red. Lo verás en la matriz de confusión."):
            self.play(FadeIn(conf, scale=0.7))
        self.limpiar()

        # ---------------- 5. EXPERIMENTO 1 ----------------
        s = self.seccion(5, "Experimento 1: CNN desde cero")
        self.decir("Primer experimento: construir nuestra propia CNN y entrenarla desde cero. Desde cero significa que empieza sin saber nada, con los pesos al azar. Así queda en Keras.")
        lineas = [
            "model = keras.Sequential([",
            "    layers.Input(shape=(32, 32, 3)),",
            "    layers.Conv2D(32, (3,3), activation='relu', padding='same'),",
            "    layers.BatchNormalization(),",
            "    layers.MaxPooling2D((2,2)),",
            "    layers.Conv2D(64, (3,3), activation='relu', padding='same'),",
            "    layers.MaxPooling2D((2,2)),",
            "    layers.Flatten(),",
            "    layers.Dense(128, activation='relu'),",
            "    layers.Dense(10, activation='softmax')",
            "])",
        ]
        c = codigo(lineas, 22).move_to(UP * 0.5)
        filas = c[1]
        self.play(FadeIn(c))
        expl = [
            ([1], "Input: cada foto entra como treinta y dos por treinta y dos por tres. Ya no la aplanamos: se queda como foto."),
            ([2], "Conv2D treinta y dos, tres por tres: treinta y dos lupas de tres por tres, con ReLU y con el marco de ceros, padding same."),
            ([3], "BatchNormalization: la que pone orden en los números entre capas."),
            ([4], "MaxPooling dos por dos: encoge la imagen a la mitad de ancho y de alto, quedándose con los máximos."),
            ([5, 6], "Otra vez convolución, ahora con sesenta y cuatro filtros, y otro pooling. Más filtros, porque aquí ya busca formas."),
            ([7, 8, 9], "Y al final: flatten, que aplana, una capa densa de ciento veintiocho neuronas, y la salida con diez neuronas y softmax, una por clase."),
        ]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[filas[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()
        f1 = self.ficha("Hiperparámetros de la CNN", "Lo que decides tú antes de entrenar: cuántas capas, cuántos filtros, tamaño del kernel, del pooling, learning rate, batch y épocas.", "🎛️", MORADO)
        with self.voz("Todo eso que eliges tú, cuántos filtros, de qué tamaño, cuántas capas, se llaman hiperparámetros. La práctica te pide justificar en una frase por qué eliges cada uno."):
            self.play(FadeIn(f1, shift=UP))
        self.limpiar()

        ax = Axes(x_range=[0, 30, 10], y_range=[0.4, 1.0, 0.2], x_length=7.5, y_length=4, tips=False, axis_config={"color": GRIS}).shift(LEFT * 1.3 + DOWN * 0.1)
        tr = ax.plot(lambda x: 0.45 + 0.52 * (1 - np.exp(-x / 7)), color=AZUL, stroke_width=5)
        va = ax.plot(lambda x: 0.45 + 0.27 * (1 - np.exp(-x / 3.5)) - 0.0015 * max(0, x - 10) ** 1.5, color=NARANJA, stroke_width=5)
        lt = VGroup(T("acierto entrenando", 22, color=AZUL), T("acierto en validación", 22, color=NARANJA)).arrange(DOWN, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.3).shift(UP * 0.8)
        xl = T("épocas →", 22, color=GRIS).next_to(ax, DOWN, buff=0.1)
        ys = VGroup(*[T(f"{v}%", 18, color=GRIS).next_to(ax.c2p(0, v / 100), LEFT, buff=0.1) for v in (40, 60, 80, 100)])
        with self.voz("La práctica te pide guardar el acierto, la accuracy, al entrenar y en validación, y dibujarlos. Con la CNN desde cero sale algo así. La línea azul, el acierto en los ejercicios de estudio, sube y sube hasta casi el cien por cien."):
            self.play(Create(ax), FadeIn(xl), FadeIn(ys))
            self.play(Create(tr), FadeIn(lt[0]), run_time=2.5)
        with self.voz("Pero la naranja, la de validación, se queda atascada en torno al setenta por ciento, e incluso empieza a bajar. ¿Te suena? Es overfitting: la red se está aprendiendo las fotos de memoria."):
            self.play(Create(va), FadeIn(lt[1]), run_time=2.5)
            hueco = DoubleArrow(ax.c2p(28, 0.70), ax.c2p(28, 0.96), buff=0, color=ROJO, stroke_width=4)
            th = T("overfitting", 24, color=ROJO).next_to(hueco, LEFT, buff=0.15)
            self.play(GrowFromCenter(hueco), Write(th))
        self.decir("Con cincuenta mil fotos, una red que empieza de cero no tiene bastantes ejemplos para aprender todo lo que hay que saber de gatos, aviones y barcos. Los siguientes tres experimentos son tres formas de arreglarlo.")
        self.limpiar()

        # ---------------- 6. DATA AUGMENTATION ----------------
        s = self.seccion(6, "Experimento 2: data augmentation")
        orig = E("🐱", 130).move_to(LEFT * 4.5 + UP * 0.4)
        to = T("original", 24, color=GRIS).next_to(orig, DOWN, buff=0.25)
        with self.voz("Segunda idea. Si faltan fotos, ¡inventémoslas! Pero no de la nada: a partir de las que ya tenemos. Coge esta foto de un gato."):
            self.play(FadeIn(orig, scale=0.6), FadeIn(to))
        pos = [RIGHT * 0 + UP * 1.2, RIGHT * 2.6 + UP * 1.2, RIGHT * 5.2 + UP * 1.2, RIGHT * 2.6 + DOWN * 1.4]
        copias = [orig.copy() for _ in range(4)]
        marcos = [Square(1.75, color=GRIS, stroke_width=2).move_to(p) for p in pos]
        nombres = ["voltear", "girar un poco", "zoom", "desplazar"]
        ets = [T(n, 22, color=AMARILLO).next_to(mk, DOWN, buff=0.15) for n, mk in zip(nombres, marcos)]
        with self.voz("Uno: voltearla, como en un espejo. Sigue siendo un gato."):
            self.play(Create(marcos[0]), copias[0].animate.move_to(pos[0]).scale(0.85))
            self.play(copias[0].animate.flip(UP), Write(ets[0]))
        with self.voz("Dos: girarla un poquito. Sigue siendo un gato."):
            self.play(Create(marcos[1]), copias[1].animate.move_to(pos[1]).scale(0.85))
            self.play(Rotate(copias[1], angle=-0.3), Write(ets[1]))
        with self.voz("Tres: acercarla, hacer zoom. Y cuatro: moverla un poco hacia un lado. Sigue siendo un gato."):
            self.play(Create(marcos[2]), copias[2].animate.move_to(pos[2]).scale(0.85))
            self.play(copias[2].animate.scale(1.25), Write(ets[2]))
            self.play(Create(marcos[3]), copias[3].animate.move_to(pos[3]).scale(0.85))
            self.play(copias[3].animate.shift(RIGHT * 0.25 + DOWN * 0.15).scale(0.8), Write(ets[3]))
        with self.voz("De una foto hemos sacado cinco distintas, y la etiqueta sigue siendo la misma: gato. Esto se llama data augmentation, que significa aumento de datos."):
            self.play(Indicate(VGroup(orig, *copias), color=AMARILLO))
        self.limpiar()
        f1 = self.ficha("Data augmentation", "Crear fotos nuevas volteando, girando, acercando o moviendo las que ya tienes. La red ve más variedad y memoriza menos.", "🪞", VERDE).shift(UP * 1.3)
        with self.voz("Así, en cada época, la red ve versiones un poco distintas de cada foto. Ya no puede aprenderse cada foto de memoria: tiene que aprender cómo es un gato de verdad. El overfitting baja."):
            self.play(FadeIn(f1, shift=UP))
        av = VGroup(E("⚠️", 55), T("Solo en el entrenamiento. ¡Nunca en el test!", 30, color=ROJO)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.4)
        with self.voz("Ojo, pregunta de examen: el aumento se aplica solo a los datos de entrenamiento. Nunca al test. El test tiene que ser el examen de verdad, con fotos reales y sin trucos."):
            self.play(FadeIn(av, shift=UP))
        self.limpiar()
        av2 = VGroup(E("🙃", 60), T("¿Voltear un 6 de arriba abajo? ¡Se convierte en 9!", 28)).arrange(RIGHT, buff=0.3).shift(UP * 1.6)
        with self.voz("Otra cosa: no todos los cambios valen para todo. Si volteas de arriba abajo un seis, se convierte en un nueve. Y un barco del revés no es algo que vayas a ver nunca. Por eso la práctica pide justificar qué transformaciones usas."):
            self.play(FadeIn(av2))
        lineas = [
            "aumento = keras.Sequential([",
            "    layers.RandomFlip('horizontal'),",
            "    layers.RandomRotation(0.1),",
            "    layers.RandomZoom(0.1),",
            "])",
        ]
        c = codigo(lineas, 26).move_to(DOWN * 0.8)
        with self.voz("En Keras son capas que se ponen al principio del modelo. RandomFlip voltea, RandomRotation gira un poquito y RandomZoom acerca. Random significa al azar: cada vez hace un cambio distinto. Y Keras las desactiva solas al evaluar."):
            self.play(FadeIn(c))
            mm = marca(c[1][1])
            self.play(Create(mm))
            self.play(Transform(mm, marca(c[1][2])))
            self.play(Transform(mm, marca(c[1][3])))
        self.limpiar()
        ax = Axes(x_range=[0, 30, 10], y_range=[0.4, 1.0, 0.2], x_length=7.5, y_length=4, tips=False, axis_config={"color": GRIS}).shift(LEFT * 1.3 + DOWN * 0.1)
        tr = ax.plot(lambda x: 0.42 + 0.38 * (1 - np.exp(-x / 8)), color=AZUL, stroke_width=5)
        va = ax.plot(lambda x: 0.44 + 0.34 * (1 - np.exp(-x / 7)), color=NARANJA, stroke_width=5)
        lt = VGroup(T("entrenando", 22, color=AZUL), T("validación", 22, color=NARANJA)).arrange(DOWN, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.3).shift(UP * 0.8)
        ys = VGroup(*[T(f"{v}%", 18, color=GRIS).next_to(ax.c2p(0, v / 100), LEFT, buff=0.1) for v in (40, 60, 80, 100)])
        with self.voz("Y así quedan ahora las curvas. Fíjate: el acierto entrenando baja un poco, porque ahora el estudio es más difícil. Pero las dos líneas van juntas, y la validación sube más que antes, por encima del setenta y cinco por ciento. Generaliza mejor."):
            self.play(Create(ax), FadeIn(ys), FadeIn(T("épocas →", 22, color=GRIS).next_to(ax, DOWN, buff=0.1)))
            self.play(Create(tr), Create(va), FadeIn(lt), run_time=3)
        fg = self.ficha("Generalizar", "Acertar con fotos que nunca ha visto. Es lo que de verdad importa: no memorizar, sino entender.", "🌍", AZUL).scale(0.6).to_edge(DOWN, buff=0.95)
        with self.voz("Generalizar significa eso: acertar con fotos nuevas, que nunca ha visto. Es el objetivo de todo."):
            self.play(FadeIn(fg, shift=UP))
        self.limpiar()

        # ---------------- 7. TRANSFER LEARNING ----------------
        s = self.seccion(7, "Transfer learning y fine-tuning")
        bici = E("🚴", 120).move_to(LEFT * 4 + UP * 0.6)
        moto = E("🏍️", 120).move_to(RIGHT * 4 + UP * 0.6)
        sabe = VGroup(*[T(t, 26, color=VERDE) for t in ["✔ mantener el equilibrio", "✔ girar el manillar", "✔ frenar a tiempo", "✔ mirar el tráfico"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(bici, DOWN, buff=0.4)
        with self.voz("Tercera idea, y la más potente. Piensa en alguien que ya sabe ir en bici. Sabe mantener el equilibrio, girar, frenar y mirar el tráfico."):
            self.play(FadeIn(bici))
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in sabe], lag_ratio=0.3), run_time=2)
        nuevo = T("✚ solo aprende: acelerar y marchas", 26, color=AMARILLO).next_to(moto, DOWN, buff=0.4)
        with self.voz("Si ahora aprende a ir en moto, no empieza de cero. Todo eso ya lo sabe y lo aprovecha. Solo le falta aprender lo nuevo: el acelerador y las marchas. Aprende muchísimo más rápido."):
            self.play(FadeIn(moto))
            self.play(sabe.animate.next_to(moto, DOWN, buff=0.4).shift(LEFT * 0.2), run_time=1.5)
            nuevo.next_to(sabe, DOWN, buff=0.2)
            self.play(Write(nuevo))
        self.limpiar()
        f1 = self.ficha("Transfer learning", "Aprovechar una red que ya aprendió otra cosa parecida, en vez de empezar de cero. Como quien sabe ir en bici y aprende antes a ir en moto.", "🚲", VERDE)
        with self.voz("Eso es el transfer learning: aprendizaje por transferencia. Cogemos una red que ya aprendió a ver fotos, y le pasamos lo que sabe a nuestro problema."):
            self.play(FadeIn(f1, shift=UP))
        self.limpiar()

        red = capas_modelo(12).move_to(LEFT * 1.3 + UP * 0.6)
        cab = RoundedRectangle(corner_radius=0.15, width=1.9, height=1.2, stroke_color=ROJO, fill_color="#1e293b", fill_opacity=1).next_to(red, RIGHT, buff=0.4)
        cabt = T("1.000\nclases", 22, color=ROJO).move_to(cab)
        tred = T("MobileNetV2", 34, color=AZUL, weight=BOLD).next_to(red, UP, buff=0.35)
        img_net = VGroup(E("🌍", 60), T("ImageNet:\n1,4 millones de fotos\n1.000 clases", 22)).arrange(DOWN, buff=0.2).move_to(LEFT * 5.5 + UP * 0.6)
        with self.voz("La red que usa la práctica se llama MobileNetV2. La hizo Google, y es pequeña y rápida, pensada para móviles. Ya viene entrenada con ImageNet: un dataset enorme de un millón cuatrocientas mil fotos y mil clases distintas."):
            self.play(FadeIn(img_net))
            self.play(LaggedStart(*[GrowFromEdge(r, DOWN) for r in red], lag_ratio=0.08), Write(tred), run_time=2)
            self.play(FadeIn(cab), Write(cabt))
        fpre = self.ficha("Preentrenada", "Una red que otra persona ya entrenó con muchísimos datos. Tú te la descargas con todo lo que sabe.", "📦", AZUL).scale(0.6).to_edge(DOWN, buff=0.95)
        with self.voz("A esto se le llama una red preentrenada: ya viene entrenada de fábrica. Sus capas ya saben ver bordes, formas, texturas y objetos. Justo lo que necesitamos."):
            self.play(FadeIn(fpre, shift=UP))
        self.play(FadeOut(fpre))
        cabeza_lbl = T("«cabeza»", 24, color=ROJO).next_to(cab, UP, buff=0.2)
        base_lbl = Brace(red, DOWN, color=AZUL)
        base_t = T("«base»: ve bordes, formas, objetos", 24, color=AZUL).next_to(base_lbl, DOWN, buff=0.1)
        with self.voz("La red tiene dos partes. La base, que es casi toda la red, y que aprende a ver. Y la cabeza, las últimas capas, que eligen entre sus mil clases."):
            self.play(GrowFromCenter(base_lbl), Write(base_t))
            self.play(Write(cabeza_lbl))
        cruz = Cross(VGroup(cab, cabt), stroke_color=ROJO, stroke_width=8)
        with self.voz("Pero a nosotros esas mil clases no nos sirven: queremos nuestras diez. Así que le quitamos la cabeza. En el código esto se escribe include top igual a false: no incluyas la parte de arriba."):
            self.play(Create(cruz))
            self.play(FadeOut(VGroup(cab, cabt, cruz, cabeza_lbl), shift=RIGHT))
        candado = E("🔒", 70).next_to(tred, RIGHT, buff=0.3)
        with self.voz("Después, congelamos la base. Congelar significa que sus pesos no se pueden tocar: se quedan como vienen. Como poner un candado. En el código: base punto trainable igual a false. Trainable significa entrenable."):
            self.play(FadeIn(candado, scale=0.5))
            self.play(red.animate.set_fill("#93c5fd", opacity=0.75).set_stroke("#bfdbfe"), run_time=1)
        nueva = RoundedRectangle(corner_radius=0.15, width=1.9, height=1.2, stroke_color=VERDE, fill_color="#14532d", fill_opacity=1).next_to(red, RIGHT, buff=0.4)
        nuevat = T("nueva\n10 clases", 22, color=WHITE).move_to(nueva)
        with self.voz("Y le ponemos una cabeza nueva, pequeñita, con diez salidas, una por clase de CIFAR. Al entrenar, solo aprende esa cabeza nueva. La base solo mira y le pasa lo que ve."):
            self.play(FadeIn(VGroup(nueva, nuevat), shift=LEFT))
            self.play(Indicate(nueva, color=VERDE))
        self.limpiar()
        f1 = self.ficha("Congelar una capa", "Bloquear sus pesos para que no cambien al entrenar. trainable = False. Son los «parámetros no entrenables».", "🔒", AZUL).shift(UP * 1.5)
        cuentas = VGroup(T("MobileNetV2 entera: ≈ 2,3 millones de parámetros", 28),
                         T("entrenables con la base congelada: ≈ 13.000", 28, color=VERDE)).arrange(DOWN, buff=0.25).move_to(DOWN * 1.3)
        with self.voz("La práctica te pide apuntar cuántos parámetros son entrenables y cuántos no. Los parámetros son los pesos. MobileNetV2 tiene unos dos millones trescientos mil. Pero con la base congelada, solo se entrenan los de la cabeza nueva: unos trece mil. Por eso entrena tan rápido."):
            self.play(FadeIn(f1, shift=UP))
            self.play(FadeIn(cuentas, shift=UP))
        self.limpiar()

        a = rejilla([[0] * 4 for _ in range(4)], 0.32, 10, texto=False).move_to(LEFT * 3 + UP * 0.4)
        a_t = T("32 × 32", 28, color=GRIS).next_to(a, DOWN, buff=0.3)
        b = rejilla([[0] * 4 for _ in range(4)], 0.75, 10, texto=False).move_to(RIGHT * 2.5 + UP * 0.4)
        b_t = T("96 × 96", 28, color=AMARILLO).next_to(b, DOWN, buff=0.3)
        with self.voz("Un detalle importante. MobileNetV2 está acostumbrada a fotos más grandes. Las de CIFAR, de treinta y dos píxeles, se le quedan pequeñas. Así que hay que agrandarlas, por ejemplo a noventa y seis por noventa y seis. Esto se llama redimensionar."):
            self.play(FadeIn(a), FadeIn(a_t))
            self.play(TransformFromCopy(a, b), FadeIn(b_t), run_time=1.5)
        av = T("Agrandar al vuelo, foto a foto: si no, ¡se acaba la memoria!", 28, color=ROJO).move_to(DOWN * 1.9)
        with self.voz("Y ojo: si agrandas las sesenta mil fotos de golpe y las guardas todas, se te acaba la memoria de Colab. Mejor agrandarlas sobre la marcha, a medida que entran en la red. Y aplicar el preprocesado propio de MobileNetV2, que pone los números en la escala que ella espera."):
            self.play(Write(av))
        self.limpiar()
        lineas = [
            "base = MobileNetV2(input_shape=(96, 96, 3),",
            "                   include_top=False, weights='imagenet')",
            "base.trainable = False",
            "model = keras.Sequential([",
            "    base,",
            "    layers.GlobalAveragePooling2D(),",
            "    layers.Dense(10, activation='softmax')",
            "])",
        ]
        c = codigo(lineas, 24).move_to(UP * 0.5)
        filas = c[1]
        self.play(FadeIn(c))
        expl = [
            ([0, 1], "Cargamos MobileNetV2 con fotos de noventa y seis por noventa y seis, sin la cabeza, include top false, y con los pesos aprendidos en ImageNet."),
            ([2], "Congelamos la base: trainable false. El candado."),
            ([5], "GlobalAveragePooling hace la media de cada mapa de características y lo deja en un solo número. Es otra forma de aplanar, más ligera que flatten."),
            ([6], "Y la cabeza nueva: diez neuronas con softmax. Solo esto aprende."),
        ]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[filas[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()

        # fine-tuning
        self.decir("Y el cuarto experimento: el fine-tuning, que significa ajuste fino. Es el último retoque.")
        red = capas_modelo(12).move_to(LEFT * 1 + UP * 0.5)
        red.set_fill("#93c5fd", opacity=0.75).set_stroke("#bfdbfe")
        cabn = RoundedRectangle(corner_radius=0.15, width=1.6, height=1.1, stroke_color=VERDE, fill_color="#14532d", fill_opacity=1).next_to(red, RIGHT, buff=0.4)
        cabnt = T("cabeza\nya entrenada", 18).move_to(cabn)
        cand = E("🔒", 60).next_to(red[:9], UP, buff=0.3)
        with self.voz("Partimos del modelo del experimento tres, con la cabeza nueva ya entrenada. Importante: no se empieza de cero otra vez, se continúa desde ahí."):
            self.play(FadeIn(red), FadeIn(cabn), FadeIn(cabnt), FadeIn(cand))
        cand2 = E("🔓", 60).next_to(red[9:], UP, buff=0.3)
        with self.voz("Ahora quitamos el candado solo a las últimas capas de la base. Las primeras, las que ven bordes y rayitas, sirven para cualquier foto y se quedan congeladas. Las últimas, las que ven objetos, son las que conviene adaptar a nuestras diez clases."):
            self.play(FadeIn(cand2, scale=0.5))
            self.play(red[9:].animate.set_fill(NARANJA, opacity=0.8).set_stroke(NARANJA), run_time=1.2)
        lr = T("learning rate MUY pequeño: 0,00001", 30, color=AMARILLO).move_to(DOWN * 1.6)
        with self.voz("Y se sigue entrenando, pero con un learning rate muy, muy pequeño: por ejemplo cero coma cero cero cero cero uno. Recuerda: el learning rate es el tamaño del paso al corregir los pesos."):
            self.play(Write(lr))
        self.limpiar()
        guit = E("🎸", 120).shift(LEFT * 4 + UP * 0.3)
        expl_g = VGroup(T("Afinar una guitarra:", 30, color=AMARILLO), T("giros pequeñitos de la clavija.", 28),
                        T("Si giras de golpe…", 28), T("¡rompes la cuerda!", 30, color=ROJO)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).shift(RIGHT * 1.5 + UP * 0.3)
        with self.voz("¿Por qué tan pequeño? Es como afinar una guitarra que ya está casi afinada. Giras la clavija un poquito. Si la giras de golpe, desafinas todo o rompes la cuerda."):
            self.play(FadeIn(guit))
            self.play(Rotate(guit, 0.15), run_time=0.4)
            self.play(Rotate(guit, -0.15), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in expl_g], lag_ratio=0.5), run_time=3)
        self.decir("Con la red pasa igual. Esos pesos ya saben mucho. Si los cambias con pasos grandes, destruyes en un momento todo lo que aprendió con ImageNet. Con pasos pequeñitos, solo los retocas.")
        self.limpiar()
        f1 = self.ficha("Fine-tuning (ajuste fino)", "Descongelar las últimas capas de una red preentrenada y seguir entrenando con un learning rate muy pequeño, para retocarla sin romperla.", "🎸", NARANJA)
        with self.voz("Eso es el fine-tuning: descongelar las últimas capas y retocarlas con mucho cuidado. Suele dar el mejor resultado de los cuatro."):
            self.play(FadeIn(f1, shift=UP))
        self.limpiar()
        lineas = [
            "base.trainable = True",
            "for capa in base.layers[:-30]:",
            "    capa.trainable = False",
            "model.compile(optimizer=keras.optimizers.Adam(1e-5),",
            "              loss='sparse_categorical_crossentropy',",
            "              metrics=['accuracy'])",
        ]
        c = codigo(lineas, 24).move_to(UP * 0.5)
        filas = c[1]
        self.play(FadeIn(c))
        expl = [
            ([0], "Primero, abrimos el candado a toda la base."),
            ([1, 2], "Y luego volvemos a cerrar todas las capas menos las treinta últimas. Menos treinta, entre corchetes, significa: todas excepto las treinta últimas."),
            ([3], "Y muy importante: volver a compilar, con un learning rate de uno por diez elevado a menos cinco. Así se escribe en Python cero coma cero cero cero cero uno."),
        ]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[filas[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()

        # ---------------- 8. COMPARACIÓN ----------------
        s = self.seccion(8, "Comparar los cuatro y elegir")
        nombres = ["CNN\ndesde cero", "CNN +\naugmentation", "MobileNetV2\ncongelada", "MobileNetV2\nfine-tuning"]
        accs = [70, 77, 85, 90]
        colb = [ROJO, NARANJA, AZUL, VERDE]
        barras = VGroup(*[Rectangle(width=1.5, height=(a - 40) / 100 * 7, fill_color=c, fill_opacity=0.9, stroke_width=0) for a, c in zip(accs, colb)])
        barras.arrange(RIGHT, buff=1.0, aligned_edge=DOWN).move_to(DOWN * 0.3)
        barras.align_to(DOWN * 1.2, DOWN)
        etq = VGroup(*[T(n, 20).next_to(b, DOWN, buff=0.15) for n, b in zip(nombres, barras)])
        vals = VGroup(*[T(f"≈{a}%", 26, color=c, weight=BOLD).next_to(b, UP, buff=0.12) for a, c, b in zip(accs, colb, barras)])
        tt = T("Acierto en test (valores orientativos)", 28, color=GRIS).to_edge(UP, buff=0.9)
        with self.voz("Al final hay que comparar los cuatro, con el mismo examen de test. Los números exactos dependen de cada uno, pero suele salir algo así. Desde cero, sobre el setenta por ciento. Con aumento de datos, algo más."):
            self.play(Write(tt))
            self.play(GrowFromEdge(barras[0], DOWN), FadeIn(etq[0]), FadeIn(vals[0]))
            self.play(GrowFromEdge(barras[1], DOWN), FadeIn(etq[1]), FadeIn(vals[1]))
        with self.voz("MobileNetV2 congelada da un buen salto, porque ya sabía ver. Y con el fine-tuning, normalmente, el mejor resultado."):
            self.play(GrowFromEdge(barras[2], DOWN), FadeIn(etq[2]), FadeIn(vals[2]))
            self.play(GrowFromEdge(barras[3], DOWN), FadeIn(etq[3]), FadeIn(vals[3]))
        self.limpiar()
        cab = ["", "Acierto", "Tiempo", "Entrenables", "Overfitting"]
        filas_t = [["Desde cero", "bajo", "medio", "cientos de miles", "mucho"],
                   ["+ augmentation", "medio", "más", "cientos de miles", "poco"],
                   ["MobileNetV2 congelada", "alto", "poco", "≈ 13.000", "poco"],
                   ["Fine-tuning", "el más alto", "más", "cientos de miles", "vigilar"]]
        tabla = VGroup()
        anchos = [3.6, 2.0, 1.6, 2.9, 2.0]
        for i, fila in enumerate([cab] + filas_t):
            x = -6.3
            for j, txt in enumerate(fila):
                t = T(txt, 22, color=AMARILLO if i == 0 else (AZUL if j == 0 else WHITE), weight=BOLD if i == 0 else NORMAL)
                t.move_to(RIGHT * (x + anchos[j] / 2) + UP * (1.9 - i * 0.75))
                tabla.add(t)
                x += anchos[j]
        lin = Line(LEFT * 6.3, RIGHT * 6.0, color=GRIS).move_to(UP * (1.9 - 0.37))
        with self.voz("La práctica pide una tabla como esta. Y avisa de una cosa muy importante: el mejor modelo no es solo el que más acierta. También cuenta cuánto tarda, cuántos parámetros entrena y cuánto memoriza."):
            self.play(FadeIn(tabla), Create(lin), run_time=2)
        self.limpiar()
        preg = self.lista([
            ("🤏", "¿Muy pocos datos?  →  transfer learning"),
            ("🗄️", "¿Muchísimos datos propios?  →  desde cero puede valer"),
            ("⚖️", "¿Equilibrio acierto / coste?  →  MobileNetV2 congelada"),
        ], size=28, buff=0.5)
        with self.voz("Y estas son las preguntas finales. Si tienes muy pocas fotos etiquetadas: transfer learning, sin duda, porque la red ya sabe ver. Si tuvieras un dataset enorme y muy distinto, como radiografías, entrenar desde cero podría tener sentido."):
            self.play(FadeIn(preg[0], shift=RIGHT))
            self.play(FadeIn(preg[1], shift=RIGHT))
        with self.voz("Y para equilibrio entre acierto y coste, la MobileNetV2 congelada suele ser una gran opción: acierta mucho y entrena rapidísimo."):
            self.play(FadeIn(preg[2], shift=RIGHT))
        self.limpiar()
        gpu = VGroup(E("🧑‍🍳", 70), T("CPU: un cocinero\nmuy listo", 24)).arrange(DOWN, buff=0.2).shift(LEFT * 4.3 + UP * 1.2)
        cocineros = VGroup(*[E("🧑‍🍳", 34) for _ in range(24)]).arrange_in_grid(3, 8, buff=0.12).shift(RIGHT * 2.3 + UP * 1.4)
        gt = T("GPU: miles de cocineros a la vez", 24).next_to(cocineros, DOWN, buff=0.25)
        with self.voz("Último detalle: todo esto entrena mucho más rápido con GPU. La GPU es la tarjeta gráfica. El procesador normal es como un cocinero muy listo. La GPU es como miles de cocineros haciendo bocadillos a la vez. Y una red neuronal son millones de cuentas sencillas: perfecto para la GPU."):
            self.play(FadeIn(gpu))
            self.play(LaggedStart(*[FadeIn(x, scale=0.5) for x in cocineros], lag_ratio=0.04), FadeIn(gt), run_time=2)
        ruta = T("Colab:  Entorno de ejecución → Cambiar tipo de entorno → GPU", 26, color=AMARILLO).move_to(DOWN * 1.6)
        with self.voz("En Google Colab se activa así: menú Entorno de ejecución, Cambiar tipo de entorno de ejecución, y eliges GPU. Es gratis."):
            self.play(Write(ruta))
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "Foto en color = 3 tablas de números (canales RGB)",
            "Red densa: pierde quién está al lado de quién y tiene demasiados pesos",
            "Convolución: un filtro (kernel) 3×3 se desliza y multiplica → mapa de características",
            "Stride = tamaño del salto · Padding = marco de ceros",
            "Pooling: quedarse con el máximo de cada 2×2 · Flatten: aplanar al final",
            "Capas: bordes → formas → objetos (cada vez más filtros)",
            "Desde cero: overfitting (~70%) · Augmentation: voltear, girar, zoom (solo train)",
            "Transfer learning: MobileNetV2 de ImageNet, base congelada + cabeza nueva",
            "Fine-tuning: descongelar las últimas capas con learning rate muy pequeño",
            "El mejor modelo no es solo el que más acierta: mira coste y overfitting",
        ])
        with self.voz("Resumen. Una foto en color son tres tablas de números. Una red normal no sirve bien porque pierde los vecinos y necesita demasiados pesos."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:2]], lag_ratio=0.4))
        with self.voz("La convolución pasa un filtro pequeño por la foto buscando patrones. El pooling encoge quedándose con lo máximo. Y capa a capa, la red ve bordes, luego formas, luego objetos."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[2:6]], lag_ratio=0.4))
        with self.voz("Desde cero, memoriza. Con aumento de datos, generaliza mejor. Con transfer learning aprovechamos una red que ya sabe ver, y con fine-tuning la retocamos con pasos pequeñitos."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[6:9]], lag_ratio=0.4))
        with self.voz("Y al comparar, no mires solo el acierto: mira también el tiempo, el coste y el overfitting."):
            self.play(FadeIn(filas[9], shift=RIGHT * 0.2))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("🚀", 120), T("¡Ya entiendes las CNN y el transfer learning!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Con esto puedes hacer la práctica cinco entendiendo cada línea. ¡Ánimo, que vas muy bien!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
