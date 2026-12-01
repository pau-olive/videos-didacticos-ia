from base import *


def codigo(lineas, size=24):
    filas = VGroup(*[Text(l if l else " ", font=MONO, font_size=size, color="#e2e8f0") for l in lineas])
    filas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    caja = RoundedRectangle(corner_radius=0.2, width=filas.width + 0.6, height=filas.height + 0.5,
                            fill_color="#020617", fill_opacity=1, stroke_color=GRIS, stroke_width=1.5).move_to(filas)
    return VGroup(caja, filas)


def marca(fila, color=AMARILLO):
    return SurroundingRectangle(fila, color=color, buff=0.08, stroke_width=3)


class Video(Clase):
    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("MP3 · Programació d'IA  ·  Vídeo de repaso", "Redes neuronales y Deep Learning", "🧠")
        self.decir("Hola Pau. En este vídeo vamos a entender, desde cero y con palabras muy fáciles, qué es una red neuronal y qué es el deep learning.")
        self.decir("No hace falta saber nada antes. Cada palabra rara que salga, la vamos a explicar con un ejemplo de la vida normal.")
        self.limpiar()

        mapa = self.lista([
            ("🎓", "1. ¿Qué significa que una máquina aprenda?"),
            ("🧮", "2. La neurona artificial"),
            ("🕸️", "3. La red neuronal y el deep learning"),
            ("🔢", "4. Cómo ve una imagen el ordenador (MNIST)"),
            ("⛰️", "5. Cómo aprende: error, culpa y bajar la montaña"),
            ("📚", "6. Épocas, lotes y el peligro de memorizar"),
            ("💻", "7. El código en Keras, palabra por palabra"),
        ], size=28, buff=0.28)
        with self.voz("Este es el plan. Siete pasos, de lo más fácil a lo más difícil. Vamos uno por uno."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.15), run_time=3)
        self.limpiar()

        # ---------------- 1. APRENDER ----------------
        s = self.seccion(1, "¿Qué significa que una máquina aprenda?")
        nino = E("👦", 120).shift(LEFT * 4)
        fotos = VGroup(E("🐱", 70), E("🐶", 70), E("🐱", 70), E("🐶", 70)).arrange(RIGHT, buff=0.4).shift(RIGHT * 1.5 + UP * 0.5)
        etiquetas = VGroup(*[T(t, 24, color=c) for t, c in [("gato", VERDE), ("perro", NARANJA), ("gato", VERDE), ("perro", NARANJA)]])
        for e, f in zip(etiquetas, fotos):
            e.next_to(f, DOWN, buff=0.15)
        with self.voz("Piensa en cómo aprende un niño pequeño a distinguir gatos y perros. Nadie le da una lista de reglas. Le enseñan muchos ejemplos: esto es un gato, esto es un perro."):
            self.play(FadeIn(nino))
            self.play(LaggedStart(*[FadeIn(VGroup(f, e), shift=UP * 0.3) for f, e in zip(fotos, etiquetas)], lag_ratio=0.4), run_time=3)
        nuevo = E("🐱", 90).shift(RIGHT * 1.5 + DOWN * 1.6)
        q = T("¿?", 40, color=AMARILLO).next_to(nuevo, RIGHT)
        with self.voz("Después de ver muchos, le enseñas un gato que no había visto nunca, y lo reconoce. Ha aprendido el patrón."):
            self.play(FadeIn(nuevo, scale=0.5), Write(q))
            self.play(Transform(q, T("¡gato!", 34, color=VERDE).next_to(nuevo, RIGHT)))
        self.decir("Una máquina que aprende hace exactamente lo mismo: le damos muchos ejemplos con su respuesta, y ella sola descubre las reglas.")
        self.limpiar()

        f1 = self.ficha("Dato y dataset", "Un dato es un ejemplo (una foto, una fila de Excel). El dataset es el montón de ejemplos con los que aprende.", "🗂️").shift(UP * 1.6)
        f2 = self.ficha("Etiqueta", "La respuesta correcta de cada ejemplo. «Esta foto ES un 7».", "🏷️", VERDE).shift(DOWN * 1.4)
        with self.voz("Dos palabras que salen todo el rato. Dato: cada ejemplo, por ejemplo una foto. Y dataset: el montón entero de ejemplos, como una hoja de Excel gigante."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Etiqueta: es la respuesta correcta de cada ejemplo. Por ejemplo: esta foto es un siete."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        f3 = self.ficha("Modelo", "El «cerebro» que ha aprendido. Le das una pregunta y te da una respuesta (una predicción).", "🤖", MORADO).shift(UP * 1.6)
        f4 = self.ficha("Entrenar", "Enseñar al modelo con ejemplos, como hacer muchos ejercicios antes de un examen.", "🏋️", NARANJA).shift(DOWN * 1.4)
        with self.voz("Modelo: es el programa que ha aprendido. Tú le das algo nuevo y él te da una respuesta. A esa respuesta la llamamos predicción."):
            self.play(FadeIn(f3, shift=UP))
        with self.voz("Y entrenar es el proceso de enseñarle con ejemplos. Como cuando tú haces muchos ejercicios antes de un examen."):
            self.play(FadeIn(f4, shift=UP))
        self.limpiar()

        # ---------------- 2. NEURONA ----------------
        s = self.seccion(2, "La neurona artificial")
        self.decir("Ahora la pieza más importante de todo el vídeo: la neurona artificial. Se llama así porque se inspira un poquito en las neuronas del cerebro, pero en realidad es una cuenta muy sencilla.")
        self.decir("Vamos a verlo con un ejemplo: una neurona que decide si vas a la playa o no.")
        entradas = VGroup(
            VGroup(E("☀️", 55), T("¿Hace sol?", 26)).arrange(RIGHT, buff=0.2),
            VGroup(E("🌡️", 55), T("¿Hace calor?", 26)).arrange(RIGHT, buff=0.2),
            VGroup(E("👫", 55), T("¿Tienes compañía?", 26)).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.7).shift(LEFT * 4.3 + UP * 0.3)
        neurona = Circle(radius=0.9, color=AMARILLO, fill_color="#1e293b", fill_opacity=1, stroke_width=5).shift(RIGHT * 1 + UP * 0.3)
        sig = T("Σ", 50, color=AMARILLO).move_to(neurona)
        flechas = VGroup(*[Arrow(e.get_right(), neurona.get_left(), buff=0.15, stroke_width=4, color=GRIS) for e in entradas])
        with self.voz("A la izquierda tenemos las entradas: la información que recibe la neurona. ¿Hace sol? ¿Hace calor? ¿Tienes con quién ir?"):
            self.play(LaggedStart(*[FadeIn(e, shift=RIGHT) for e in entradas], lag_ratio=0.4), run_time=2.5)
        with self.voz("Todas esas entradas llegan a la neurona, que es este círculo."):
            self.play(GrowFromCenter(neurona), Write(sig), *[GrowArrow(f) for f in flechas])
        valores = VGroup(*[T(v, 30, color=AZUL, weight=BOLD) for v in ["1", "1", "0"]])
        for v, e in zip(valores, entradas):
            v.next_to(e, LEFT, buff=0.25)
        with self.voz("Las entradas son números. Uno significa sí, y cero significa no. Hoy hace sol, uno. Hace calor, uno. Pero no tienes compañía, cero."):
            self.play(LaggedStart(*[FadeIn(v, scale=1.5) for v in valores], lag_ratio=0.5), run_time=2)
        pesos = VGroup(*[T(w, 28, color=NARANJA, weight=BOLD) for w in ["× 3", "× 2", "× 5"]])
        for p, f in zip(pesos, flechas):
            p.move_to(f.get_center() + UP * 0.3)
        with self.voz("Ahora viene lo importante: los pesos. Cada entrada se multiplica por un número que dice cuánto te importa. Para ti, ir acompañado importa mucho, así que tiene peso cinco. El sol, tres. El calor, dos."):
            self.play(LaggedStart(*[Write(p) for p in pesos], lag_ratio=0.5), run_time=2)
        fp = self.ficha("Peso", "Cuánto importa cada entrada. Es como el volumen de cada instrumento en una canción.", "🎚️", NARANJA).scale(0.7).to_edge(DOWN, buff=1.1)
        with self.voz("Un peso es como el botón de volumen de cada instrumento en una canción. Subes lo que importa, bajas lo que no. Y aprender, para una red neuronal, es justamente ir ajustando estos botones."):
            self.play(FadeIn(fp, shift=UP))
        self.play(FadeOut(fp))
        cuenta = T("1×3 + 1×2 + 0×5 = 5", 34, color=WHITE).next_to(neurona, DOWN, buff=0.5)
        with self.voz("La neurona multiplica y suma. Uno por tres, más uno por dos, más cero por cinco. Total: cinco. Este símbolo raro, la letra griega sigma, solo significa sumar."):
            self.play(Write(cuenta), run_time=2.5)
        cuenta2 = T("5 + sesgo (−4) = 1", 34, color=WHITE).next_to(neurona, DOWN, buff=0.5)
        with self.voz("Luego se le suma un número más, que se llama sesgo. El sesgo es como tus ganas de base: si eres muy casero, tu sesgo es negativo, por ejemplo menos cuatro. Cinco menos cuatro, uno."):
            self.play(Transform(cuenta, cuenta2))
        salida = VGroup(E("🏖️", 70), T("¡Vas a la playa!", 30, color=VERDE)).arrange(DOWN).shift(RIGHT * 5 + UP * 0.3)
        fl = Arrow(neurona.get_right(), salida.get_left(), buff=0.15, color=VERDE, stroke_width=5)
        with self.voz("Y por último, la función de activación decide la respuesta final: si el resultado es positivo, la neurona se enciende y dice: sí, vas a la playa."):
            self.play(GrowArrow(fl), FadeIn(salida, shift=RIGHT), neurona.animate.set_fill(AMARILLO, opacity=0.35))
        self.decir("Y ya está. Eso es una neurona: multiplica cada entrada por su peso, lo suma todo, suma el sesgo, y la activación decide la salida.")
        self.limpiar()

        formula = T("salida = activación( entrada₁·peso₁ + entrada₂·peso₂ + … + sesgo )", 30, color=AMARILLO)
        with self.voz("En los apuntes lo verás escrito así. Parece difícil, pero es justo lo que acabamos de hacer con la playa."):
            self.play(Write(formula), run_time=2.5)
        self.limpiar()

        # activaciones
        self.decir("Vamos a ver las tres funciones de activación que salen en clase. Son como el interruptor de la neurona.")
        ax = Axes(x_range=[-4, 4, 1], y_range=[-0.5, 4, 1], x_length=5, y_length=3.2, tips=False,
                  axis_config={"color": GRIS}).shift(LEFT * 3.3 + DOWN * 0.3)
        relu = ax.plot(lambda x: max(0, x), color=VERDE, stroke_width=5)
        t_relu = T("ReLU", 36, color=VERDE, weight=BOLD).next_to(ax, UP)
        with self.voz("La primera es ReLU. Es la más usada en las capas del medio. Su regla es facilísima: si el número es negativo, lo convierte en cero, apagado. Si es positivo, lo deja pasar tal cual."):
            self.play(Create(ax), Write(t_relu))
            self.play(Create(relu), run_time=2)
        ax2 = Axes(x_range=[-6, 6, 2], y_range=[0, 1, 0.5], x_length=5, y_length=3.2, tips=False,
                   axis_config={"color": GRIS}).shift(RIGHT * 3.3 + DOWN * 0.3)
        sigm = ax2.plot(lambda x: 1 / (1 + np.exp(-x)), color=AZUL, stroke_width=5)
        t_sig = T("Sigmoide", 36, color=AZUL, weight=BOLD).next_to(ax2, UP)
        with self.voz("La segunda es la sigmoide, esta curva en forma de ese. Convierte cualquier número en un valor entre cero y uno, o sea, en un porcentaje. Se usa cuando la respuesta es sí o no."):
            self.play(Create(ax2), Write(t_sig))
            self.play(Create(sigm), run_time=2)
        self.limpiar()
        nombres = ["gato", "perro", "pájaro"]
        porc = [0.7, 0.2, 0.1]
        barras = VGroup()
        for i, (n, p) in enumerate(zip(nombres, porc)):
            b = Rectangle(width=1.3, height=p * 5, fill_color=[MORADO, NARANJA, AZUL][i], fill_opacity=0.9, stroke_width=0)
            barras.add(b)
        barras.arrange(RIGHT, buff=0.8, aligned_edge=DOWN).shift(DOWN * 0.8)
        etq = VGroup(*[T(f"{n}\n{int(p*100)}%", 28) for n, p in zip(nombres, porc)])
        for e, b in zip(etq, barras):
            e.next_to(b, DOWN, buff=0.2)
        t_sm = T("Softmax", 40, color=MORADO, weight=BOLD).to_edge(UP, buff=1.2)
        with self.voz("Y la tercera es softmax. Se usa en la última capa cuando hay varias opciones. Reparte el cien por cien entre todas: setenta por ciento gato, veinte perro, diez pájaro. Gana la más alta."):
            self.play(Write(t_sm))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in barras], lag_ratio=0.3), FadeIn(etq), run_time=2.5)
        self.limpiar()

        # ---------------- 3. RED ----------------
        s = self.seccion(3, "La red neuronal y el deep learning")
        g, cols, lin = red_neuronal((3, 5, 5, 2), dx=2.6, dy=0.8)
        g.shift(DOWN * 0.2)
        with self.voz("Una sola neurona sabe poco. Pero si juntamos muchas, colocadas en filas, tenemos una red neuronal. Cada fila se llama capa."):
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in cols], lag_ratio=0.3), run_time=2)
            self.play(Create(lin), run_time=2)
        nombres = [("Capa de entrada", AZUL, cols[0]), ("Capas ocultas", MORADO, VGroup(cols[1], cols[2])), ("Capa de salida", VERDE, cols[3])]
        rot = VGroup()
        for txt, c, obj in nombres:
            r = T(txt, 24, color=c).next_to(obj, UP, buff=0.35)
            rot.add(r)
        with self.voz("La primera capa es la de entrada: por ahí entran los datos. La última es la de salida: ahí sale la respuesta. Y las del medio se llaman capas ocultas, porque nadie las ve desde fuera. Ahí es donde la red descubre los patrones."):
            self.play(FadeIn(rot[0]), cols[0].animate.set_stroke(AZUL))
            self.play(FadeIn(rot[2]), cols[3].animate.set_stroke(VERDE))
            self.play(FadeIn(rot[1]), cols[1].animate.set_stroke(MORADO), cols[2].animate.set_stroke(MORADO))
        with self.voz("La información viaja de izquierda a derecha, de capa en capa, como en una cadena de montaje. Cada neurona hace su cuentecita y le pasa el resultado a la siguiente capa."):
            for _ in range(2):
                self.play(LaggedStart(*[c.animate(rate_func=there_and_back).set_fill(AMARILLO, opacity=0.8) for c in cols], lag_ratio=0.35), run_time=2)
        fd = self.ficha("Capa densa (Dense)", "Una capa donde cada neurona está conectada con TODAS las de la capa anterior. Por eso hay tantas líneas.", "🕸️").scale(0.75).to_edge(DOWN, buff=1)
        with self.voz("Cuando cada neurona está conectada con todas las de la capa anterior, como aquí, se llama capa densa. En inglés, Dense. Esta palabra la vas a ver en el código."):
            self.play(FadeIn(fd, shift=UP))
        self.limpiar()
        prof = VGroup(red_neuronal((3, 4, 2), dx=1.2, dy=0.6, radio=0.15)[0], red_neuronal((3, 4, 4, 4, 4, 4, 2), dx=1.0, dy=0.6, radio=0.15)[0]).arrange(RIGHT, buff=1.5).shift(UP * 0.3)
        tt = VGroup(T("Poco profunda", 28, color=GRIS).next_to(prof[0], DOWN), T("Profunda = Deep Learning", 28, color=AMARILLO).next_to(prof[1], DOWN))
        with self.voz("¿Y qué es el deep learning? Deep significa profundo. Deep learning es simplemente usar redes con muchas capas ocultas. Cuantas más capas, más profunda es la red."):
            self.play(FadeIn(prof[0]), FadeIn(tt[0]))
            self.play(FadeIn(prof[1]), FadeIn(tt[1]))
        self.decir("Cada capa aprende algo un poco más complicado que la anterior. Con imágenes, las primeras capas ven rayitas y bordes, las siguientes ven formas como círculos, y las últimas ya reconocen números enteros o caras.")
        self.limpiar()

        # ---------------- 4. MNIST ----------------
        s = self.seccion(4, "Cómo ve una imagen el ordenador (MNIST)")
        self.decir("En la práctica tres usáis un dataset famosísimo que se llama MNIST. Son setenta mil fotos de números escritos a mano, del cero al nueve.")
        cuadro = VGroup()
        siete = ["00000000", "01111110", "00000110", "00001100", "00011000", "00110000", "00110000", "00000000"]
        for i, fila in enumerate(siete):
            for j, ch in enumerate(fila):
                sq = Square(0.55, stroke_width=1, stroke_color="#334155", fill_color=WHITE, fill_opacity=0.95 if ch == "1" else 0.04)
                sq.move_to(RIGHT * (j - 3.5) * 0.55 + DOWN * (i - 3.5) * 0.55)
                cuadro.add(sq)
        cuadro.shift(LEFT * 3)
        with self.voz("Para el ordenador, una imagen es una cuadrícula de cuadraditos. Cada cuadradito se llama píxel. Aquí tienes un siete hecho con píxeles."):
            self.play(LaggedStart(*[FadeIn(q) for q in cuadro], lag_ratio=0.01), run_time=2.5)
        nums = VGroup()
        for k, q in enumerate(cuadro):
            v = "255" if q.get_fill_opacity() > 0.5 else "0"
            nums.add(Text(v, font=MONO, font_size=13, color=BLACK if v == "255" else GRIS).move_to(q))
        with self.voz("Y cada píxel en realidad es un número: cero si es negro, sin tinta, y doscientos cincuenta y cinco si es blanco del todo. Los grises son números intermedios. Así que una imagen, para el ordenador, es una tabla de números."):
            self.play(FadeIn(nums), run_time=1.5)
        info = VGroup(T("Imágenes de 28 × 28 píxeles", 28), T("= 784 números por imagen", 28, color=AMARILLO),
                      T("60.000 para entrenar", 28, color=VERDE), T("10.000 para el examen (test)", 28, color=ROJO),
                      T("10 clases: del 0 al 9", 28, color=AZUL)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(RIGHT * 3.2)
        with self.voz("En MNIST, cada imagen mide veintiocho por veintiocho píxeles. Veintiocho por veintiocho son setecientos ochenta y cuatro números por imagen. Hay sesenta mil fotos para entrenar, diez mil para el examen final, y diez clases posibles, del cero al nueve."):
            self.play(LaggedStart(*[FadeIn(i, shift=LEFT * 0.3) for i in info], lag_ratio=0.5), run_time=4)
        self.limpiar()
        f1 = self.ficha("Clase", "Cada respuesta posible. En MNIST hay 10 clases: los dígitos del 0 al 9.", "🔟", AZUL).shift(UP * 1.6)
        f2 = self.ficha("Train y Test", "Train: los ejercicios para estudiar. Test: el examen con preguntas que nunca ha visto.", "📝", ROJO).shift(DOWN * 1.4)
        with self.voz("Clase significa cada respuesta posible. Aquí, cada dígito es una clase."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y train y test: los datos de train son los ejercicios con los que estudia. Los de test son el examen final, con fotos que no ha visto nunca. Así sabemos si de verdad ha aprendido o solo ha memorizado."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        self.decir("Antes de dárselas a la red, hay que preparar las imágenes. Dos pasos.")
        a = T("255", 60, color=WHITE).shift(LEFT * 3)
        b = T("÷ 255  →  1.0", 60, color=VERDE).next_to(a, RIGHT)
        t1 = T("Paso 1: normalizar", 36, color=AMARILLO).to_edge(UP, buff=1.2)
        with self.voz("Paso uno, normalizar. Dividimos cada número entre doscientos cincuenta y cinco, para que todos queden entre cero y uno. A la red le cuesta mucho menos aprender con números pequeños, igual que a ti te cuesta menos sumar números pequeños."):
            self.play(Write(t1), FadeIn(a))
            self.play(Write(b))
        self.limpiar()
        t2 = T("Paso 2: aplanar (flatten)", 36, color=AMARILLO).to_edge(UP, buff=1.2)
        grid = VGroup(*[Square(0.35, stroke_width=1, fill_color=[AZUL, MORADO, VERDE, NARANJA][i // 4], fill_opacity=0.8) for i in range(16)]).arrange_in_grid(4, 4, buff=0)
        grid.shift(LEFT * 3.5)
        fila = grid.copy().arrange(RIGHT, buff=0).scale(0.9).shift(DOWN * 1.5)
        with self.voz("Paso dos, aplanar. Una red densa no entiende cuadrados, solo filas. Así que cogemos la cuadrícula y ponemos sus filas una detrás de otra, en una sola tira. Veintiocho por veintiocho se convierte en una tira de setecientos ochenta y cuatro números."):
            self.play(Write(t2), FadeIn(grid))
            self.play(Transform(grid, fila), run_time=2.5)
        self.limpiar()

        # ---------------- 5. APRENDER ----------------
        s = self.seccion(5, "Cómo aprende: error, culpa y bajar la montaña")
        self.decir("Ahora la parte que más cuesta entender, pero te la voy a contar como un cuento. Al principio, los pesos de la red son números al azar. La red no sabe nada. Aprender son cuatro pasos que se repiten miles de veces.")
        pasos = VGroup(
            VGroup(E("➡️", 50), T("1. Adivina (forward)", 30)).arrange(RIGHT, buff=0.3),
            VGroup(E("📉", 50), T("2. Mide el error (pérdida o loss)", 30)).arrange(RIGHT, buff=0.3),
            VGroup(E("⬅️", 50), T("3. Reparte la culpa hacia atrás (backpropagation)", 30)).arrange(RIGHT, buff=0.3),
            VGroup(E("🔧", 50), T("4. Corrige los pesos (optimizador)", 30)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        with self.voz("Uno: adivinar. Dos: medir cuánto se ha equivocado. Tres: repartir la culpa hacia atrás. Cuatro: corregir los pesos. Y vuelta a empezar."):
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.3) for p in pasos], lag_ratio=0.6), run_time=4)
        self.limpiar()

        g, cols, lin = red_neuronal((4, 5, 5, 3), dx=2.3, dy=0.75)
        g.shift(LEFT * 1 + DOWN * 0.1)
        img = E("✍️", 70).next_to(g, LEFT, buff=0.4)
        with self.voz("Paso uno, forward, que significa hacia delante. Metemos una imagen, por ejemplo un siete, y los números viajan por la red hasta la salida."):
            self.play(FadeIn(g), FadeIn(img))
            self.play(LaggedStart(*[c.animate(rate_func=there_and_back).set_fill(AZUL, opacity=0.9) for c in cols], lag_ratio=0.35), run_time=2.5)
        pred = T("Dice: «1» (40%)", 28, color=ROJO).next_to(g, RIGHT, buff=0.4)
        real = T("Era: «7»", 28, color=VERDE).next_to(pred, DOWN)
        with self.voz("La red, que aún no sabe nada, dice: creo que es un uno. Pero era un siete. Se ha equivocado."):
            self.play(Write(pred))
            self.play(Write(real))
        fl = self.ficha("Función de pérdida (loss)", "La nota de lo mal que lo ha hecho. Error grande = loss alta. El objetivo es que baje.", "📉", ROJO).scale(0.7).to_edge(DOWN, buff=1)
        with self.voz("Paso dos: medir el error. El número que mide lo mal que lo ha hecho se llama pérdida, o loss en inglés. Es como una nota al revés: cuanto más baja, mejor. Todo el entrenamiento consiste en hacer que la loss baje."):
            self.play(FadeIn(fl, shift=UP))
        self.play(FadeOut(fl))
        with self.voz("Paso tres, backpropagation, que significa propagar hacia atrás. Es como cuando un equipo pierde un partido y el entrenador revisa la jugada hacia atrás para ver quién tuvo más culpa. Cada peso recibe su parte de culpa."):
            self.play(LaggedStart(*[c.animate(rate_func=there_and_back).set_fill(ROJO, opacity=0.9) for c in reversed(cols)], lag_ratio=0.35), run_time=2.5)
            self.play(lin.animate.set_color(ROJO), run_time=1)
        with self.voz("Y paso cuatro: cada peso se corrige un poquito, según la culpa que tenía. El que más culpa tenía, más cambia. Quien hace esta corrección se llama optimizador."):
            self.play(lin.animate.set_color(VERDE), run_time=1.5)
            self.play(lin.animate.set_color(GRIS), run_time=0.8)
        self.limpiar()

        # descenso de gradiente
        self.decir("¿Pero cómo sabe hacia dónde corregir? Aquí entra una idea preciosa que se llama descenso de gradiente. Imagínate esto.")
        ax = Axes(x_range=[-3, 3, 1], y_range=[0, 9, 3], x_length=9, y_length=4.5, tips=False, axis_config={"color": GRIS}).shift(DOWN * 0.6)
        curva = ax.plot(lambda x: x ** 2, color=AZUL, stroke_width=5)
        xl = T("valor del peso", 22, color=GRIS).next_to(ax, DOWN, buff=0.1)
        yl = T("error", 22, color=GRIS).next_to(ax, LEFT, buff=0.1)
        bola = Dot(ax.c2p(-2.6, 2.6 ** 2), radius=0.16, color=AMARILLO)
        pers = E("🧍", 50).next_to(bola, UP, buff=0)
        with self.voz("Estás en lo alto de una montaña, con niebla, y quieres bajar al valle. No ves nada. ¿Qué haces? Tocas el suelo con el pie, notas hacia dónde baja, y das un pasito en esa dirección."):
            self.play(Create(ax), Create(curva), FadeIn(xl), FadeIn(yl))
            self.play(FadeIn(bola), FadeIn(pers))
        with self.voz("La altura de la montaña es el error. El fondo del valle es donde el error es mínimo. Y la pendiente que notas con el pie es el gradiente: te dice hacia dónde sube, para que tú vayas al revés."):
            xs = [-2.6, -1.9, -1.3, -0.85, -0.5, -0.25, -0.1]
            for x in xs[1:]:
                self.play(bola.animate.move_to(ax.c2p(x, x * x)), pers.animate.move_to(ax.c2p(x, x * x) + UP * 0.45), run_time=0.6)
        fondo = T("¡error mínimo!", 28, color=VERDE).next_to(ax.c2p(0, 0), UP, buff=0.6)
        self.play(Write(fondo))
        self.limpiar()
        self.decir("¿Y de qué tamaño son los pasos? Eso lo decide la tasa de aprendizaje, en inglés learning rate.")
        axa = Axes(x_range=[-3, 3, 1], y_range=[0, 9, 3], x_length=5.5, y_length=3.5, tips=False, axis_config={"color": GRIS}).shift(LEFT * 3.4 + DOWN * 0.5)
        axb = axa.copy().shift(RIGHT * 6.8)
        ca, cb = axa.plot(lambda x: x * x, color=AZUL), axb.plot(lambda x: x * x, color=AZUL)
        ta = T("Learning rate GRANDE", 26, color=ROJO).next_to(axa, UP)
        tb = T("Learning rate pequeño", 26, color=VERDE).next_to(axb, UP)
        da, db = Dot(axa.c2p(-2.5, 6.25), color=AMARILLO, radius=0.13), Dot(axb.c2p(-2.5, 6.25), color=AMARILLO, radius=0.13)
        self.play(Create(axa), Create(axb), Create(ca), Create(cb), Write(ta), Write(tb), FadeIn(da), FadeIn(db))
        with self.voz("Si los pasos son enormes, saltas de un lado al otro del valle y nunca llegas al fondo. Si son pequeñitos, llegas seguro, pero tardas muchísimo. Hay que buscar un término medio."):
            for x in [2.4, -2.3, 2.35, -2.3]:
                self.play(da.animate.move_to(axa.c2p(x, x * x)), run_time=0.45)
            for x in [-2.2, -1.9, -1.6, -1.35, -1.1, -0.9]:
                self.play(db.animate.move_to(axb.c2p(x, x * x)), run_time=0.4)
        self.limpiar()
        f1 = self.ficha("Optimizador (Adam, SGD)", "El «entrenador» que decide cómo corregir los pesos. Adam es el más usado porque ajusta solo el tamaño del paso.", "🧑‍🏫", MORADO)
        with self.voz("El optimizador es quien hace estas correcciones. Los dos nombres que verás son SGD, el clásico, y Adam, el más usado, porque va ajustando él solo el tamaño de los pasos."):
            self.play(FadeIn(f1, shift=UP))
        self.limpiar()

        # ---------------- 6. EPOCAS ----------------
        s = self.seccion(6, "Épocas, lotes y el peligro de memorizar")
        libro = E("📖", 110).shift(LEFT * 4)
        fe = self.ficha("Época (epoch)", "Una vuelta completa a TODOS los ejemplos de entrenamiento. 10 épocas = leerse el libro 10 veces.", "🔁", AZUL).scale(0.8).shift(RIGHT * 2 + UP * 1.4)
        fb = self.ficha("Lote (batch)", "Un grupito de ejemplos que se estudian juntos antes de corregir. Por ejemplo, de 128 en 128.", "📦", NARANJA).scale(0.8).shift(RIGHT * 2 + DOWN * 1.5)
        with self.voz("Imagina que tienes que estudiarte un libro. Una época es leerte el libro entero una vez. Si entrenas diez épocas, la red ve todas las fotos diez veces."):
            self.play(FadeIn(libro), FadeIn(fe, shift=LEFT))
        with self.voz("Pero no se lee todo de golpe: se lee por capítulos. Cada capítulo es un lote, en inglés batch. La red mira, por ejemplo, ciento veintiocho fotos, corrige los pesos, y pasa a las siguientes ciento veintiocho."):
            self.play(FadeIn(fb, shift=LEFT))
        cuenta = T("60.000 fotos ÷ 128 por lote ≈ 469 correcciones por época", 28, color=AMARILLO).to_edge(DOWN, buff=1.1)
        with self.voz("Así que con sesenta mil fotos y lotes de ciento veintiocho, la red se corrige unas cuatrocientas setenta veces en cada época."):
            self.play(Write(cuenta))
        self.limpiar()

        self.decir("Y ahora, el gran peligro: memorizar en vez de aprender. Se llama overfitting, o sobreajuste.")
        ax = Axes(x_range=[0, 20, 5], y_range=[0, 1, 0.5], x_length=8, y_length=4, tips=False, axis_config={"color": GRIS}).shift(DOWN * 0.4 + LEFT * 0.8)
        tr = ax.plot(lambda x: 0.9 * np.exp(-x / 4) + 0.03, color=AZUL, stroke_width=5)
        va = ax.plot(lambda x: 0.9 * np.exp(-x / 4) + 0.12 + 0.004 * max(0, x - 6) ** 2, color=NARANJA, stroke_width=5)
        lt = VGroup(T("error en entrenamiento", 22, color=AZUL), T("error en validación", 22, color=NARANJA)).arrange(DOWN, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.2)
        xl = T("épocas →", 22, color=GRIS).next_to(ax, DOWN, buff=0.1)
        with self.voz("Mira este gráfico. Se llama curva de aprendizaje. En el eje de abajo, las épocas. La línea azul es el error con los ejercicios de estudio. La naranja, el error con ejercicios de validación, que la red no usa para aprender: es como un examen de prueba."):
            self.play(Create(ax), FadeIn(xl))
            self.play(Create(tr), Create(va), FadeIn(lt), run_time=3)
        linea = DashedLine(ax.c2p(6, 0), ax.c2p(6, 1), color=ROJO)
        mem = T("aquí empieza a memorizar", 24, color=ROJO).next_to(linea, UP, buff=0.1)
        with self.voz("Al principio, las dos bajan juntas: está aprendiendo. Pero llega un punto en que la azul sigue bajando y la naranja empieza a subir. ¡Alarma! La red se está aprendiendo las fotos de memoria, como un alumno que memoriza las respuestas del libro y luego suspende el examen."):
            self.play(Create(linea), Write(mem))
        self.limpiar()
        sol = self.lista([("🎲", "Dropout: apagar neuronas al azar mientras entrena"),
                          ("✋", "EarlyStopping: parar cuando la validación deja de mejorar"),
                          ("➕", "Más datos, o una red más pequeña")], size=30)
        with self.voz("Soluciones. Dropout: apagar algunas neuronas al azar mientras entrena, para que no dependa siempre de las mismas. Es como entrenar un equipo de fútbol donde cada día faltan jugadores distintos: todos tienen que aprender a jugar."):
            self.play(FadeIn(sol[0], shift=RIGHT))
        with self.voz("EarlyStopping, que significa parar pronto: dejar de entrenar justo cuando el examen de prueba deja de mejorar. Y también ayuda tener más datos o usar una red más pequeña."):
            self.play(FadeIn(sol[1], shift=RIGHT))
            self.play(FadeIn(sol[2], shift=RIGHT))
        fu = self.ficha("Underfitting", "Lo contrario: no ha estudiado suficiente. Falla en los ejercicios Y en el examen.", "😴", GRIS).scale(0.7).to_edge(DOWN, buff=1)
        with self.voz("Lo contrario se llama underfitting: la red es demasiado simple o ha estudiado poco, y falla en todo."):
            self.play(FadeIn(fu, shift=UP))
        self.limpiar()

        # ---------------- 7. KERAS ----------------
        s = self.seccion(7, "El código en Keras, palabra por palabra")
        self.decir("Último paso: el código de la práctica. Primero, dos nombres. TensorFlow es el motor, la librería de Google que hace todas las cuentas. Keras es el volante: una forma fácil de manejar ese motor.")
        ft = self.ficha("Tensor", "Una caja de números. Una lista, una tabla, o un cubo de números. Las imágenes son tensores.", "🧊", AZUL)
        with self.voz("Y un tensor es simplemente una caja de números: puede ser una lista, una tabla o un cubo. Por eso se llama TensorFlow: los tensores fluyen por la red."):
            self.play(FadeIn(ft, shift=UP))
        self.limpiar()
        lineas = [
            "model = keras.Sequential([",
            "    keras.layers.Input(shape=(784,)),",
            "    keras.layers.Dense(128, activation='relu'),",
            "    keras.layers.Dropout(0.2),",
            "    keras.layers.Dense(10, activation='softmax')",
            "])",
        ]
        c = codigo(lineas, 26).shift(UP * 0.8)
        filas = c[1]
        self.play(FadeIn(c))
        expl = [
            (0, "Sequential significa secuencial: las capas van una detrás de otra, en fila. Así se crea el modelo."),
            (1, "Input, entrada: le decimos que cada imagen llega como una tira de setecientos ochenta y cuatro números."),
            (2, "Dense ciento veintiocho: una capa oculta densa con ciento veintiocho neuronas, y con la activación ReLU, la que apaga los negativos."),
            (3, "Dropout cero coma dos: en cada paso de entrenamiento apaga al azar el veinte por ciento de las neuronas, para que no memorice."),
            (4, "Y la capa de salida: diez neuronas, una por cada dígito, con softmax, que reparte el cien por cien entre los diez números."),
        ]
        m = None
        for i, texto in expl:
            nm = marca(filas[i])
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()
        lineas2 = [
            "model.compile(optimizer='adam',",
            "              loss='sparse_categorical_crossentropy',",
            "              metrics=['accuracy'])",
            "model.fit(x_train, y_train, epochs=10, batch_size=128,",
            "          validation_split=0.1)",
            "model.evaluate(x_test, y_test)",
            "model.predict(x_nuevas)",
        ]
        c = codigo(lineas2, 24).shift(UP * 0.7)
        filas = c[1]
        self.play(FadeIn(c))
        expl2 = [
            ([0], "Compile, que es como preparar la mochila antes de entrenar. Optimizer adam: el entrenador que corrige los pesos."),
            ([1], "Loss: la función de error. Este nombre tan largo es la que se usa cuando hay varias clases y las etiquetas son números del cero al nueve. Entropía cruzada significa, en cristiano, cuánto se sorprende la red con la respuesta correcta."),
            ([2], "Metrics accuracy: además, que nos diga el porcentaje de aciertos. Accuracy significa exactitud."),
            ([3, 4], "Fit significa ajustar: aquí es donde entrena de verdad. Diez épocas, lotes de ciento veintiocho, y guarda un diez por ciento de los datos como examen de prueba, la validación."),
            ([5], "Evaluate: el examen final con los datos de test, que nunca ha visto."),
            ([6], "Y predict: usar la red ya entrenada con imágenes nuevas. Para eso sirve todo esto."),
        ]
        m = None
        for idx, texto in expl2:
            nm = marca(VGroup(*[filas[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()
        flujo = VGroup(*[T(x, 28, color=c) for x, c in [("Datos", AZUL), ("Preparar", AZUL), ("Modelo", MORADO), ("compile", NARANJA), ("fit", NARANJA), ("evaluate", VERDE), ("predict", VERDE)]])
        flujo.arrange(RIGHT, buff=0.55)
        flechas = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, stroke_width=3, max_tip_length_to_length_ratio=0.3) for a, b in zip(flujo[:-1], flujo[1:])])
        with self.voz("Este es el camino completo que pide la práctica: datos, preparar, crear el modelo, compile, fit, evaluate y predict. Si entiendes esta frase, entiendes la práctica tres."):
            self.play(LaggedStart(*[FadeIn(f) for f in flujo], lag_ratio=0.25), Create(flechas), run_time=3.5)
        self.limpiar()
        self.decir("Una cosa más. Una red así, en MNIST, acierta alrededor del noventa y ocho por ciento. Y los errores típicos son los que también cometería una persona: confundir un cuatro con un nueve, o un tres con un cinco. Para verlos se usa la matriz de confusión.")
        mc = VGroup()
        datos = [[95, 1, 4], [2, 96, 2], [5, 1, 94]]
        lab = ["4", "7", "9"]
        for i in range(3):
            for j in range(3):
                v = datos[i][j]
                sq = Square(1.1, stroke_color=GRIS, fill_color=VERDE if i == j else ROJO, fill_opacity=v / 100 if i == j else v / 10)
                sq.move_to(RIGHT * (j - 1) * 1.1 + DOWN * (i - 1) * 1.1)
                mc.add(VGroup(sq, T(str(v), 30)))
        cab = VGroup(*[T(l, 30, color=AMARILLO).move_to(RIGHT * (j - 1) * 1.1 + UP * 1.9) for j, l in enumerate(lab)],
                     *[T(l, 30, color=AMARILLO).move_to(LEFT * 2 + DOWN * (i - 1) * 1.1) for i, l in enumerate(lab)])
        tx = VGroup(T("lo que dice la red →", 22, color=GRIS).move_to(UP * 2.6), T("lo que era ↓", 22, color=GRIS).move_to(LEFT * 3.3 + UP * 1.9))
        with self.voz("En cada fila, lo que era de verdad. En cada columna, lo que dijo la red. La diagonal verde son los aciertos. Fuera de la diagonal, los errores: aquí ves que algunos nueves los confundió con cuatros."):
            self.play(FadeIn(mc), FadeIn(cab), FadeIn(tx))
            self.play(Indicate(mc[6], color=ROJO), Indicate(mc[2], color=ROJO))
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "Neurona = entradas × pesos + sesgo → activación",
            "Pesos = la importancia de cada entrada (lo que se aprende)",
            "ReLU apaga negativos · Sigmoide da 0-1 · Softmax reparte el 100%",
            "Red = capas: entrada, ocultas y salida. Deep = muchas capas",
            "Imagen = tabla de números (píxeles). Normalizar ÷255 y aplanar a 784",
            "Aprender: forward → loss → backpropagation → optimizador",
            "Descenso de gradiente = bajar la montaña con niebla; learning rate = tamaño del paso",
            "Época = una vuelta a todo; batch = grupito de ejemplos",
            "Overfitting = memorizar. Se arregla con Dropout y EarlyStopping",
            "Keras: Sequential → compile → fit → evaluate → predict",
        ])
        with self.voz("Resumen de lo que tienes que saber. Una neurona multiplica entradas por pesos, suma el sesgo y aplica la activación. Los pesos son lo que la red aprende."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:3]], lag_ratio=0.4))
        with self.voz("Una red son capas de neuronas; si tiene muchas, es deep learning. Una imagen es una tabla de números que normalizamos y aplanamos."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[3:5]], lag_ratio=0.4))
        with self.voz("Para aprender: adivina, mide el error, reparte la culpa hacia atrás y corrige, bajando la montaña del error paso a paso."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[5:7]], lag_ratio=0.4))
        with self.voz("Se entrena por épocas y lotes, vigilando que no memorice. Y en Keras todo esto son cinco palabras: Sequential, compile, fit, evaluate y predict."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[7:]], lag_ratio=0.4))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("💪", 120), T("¡Ya sabes lo básico de las redes neuronales!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Con esto ya puedes seguir la clase y entender la práctica. Si algo no ha quedado claro, vuelve a ver la parte que te cueste. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
