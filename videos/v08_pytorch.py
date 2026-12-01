from base import *


def codigo(lineas, size=24):
    filas = VGroup(*[Text(l if l else " ", font=MONO, font_size=size, color="#e2e8f0") for l in lineas])
    filas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    caja = RoundedRectangle(corner_radius=0.2, width=filas.width + 0.6, height=filas.height + 0.5,
                            fill_color="#020617", fill_opacity=1, stroke_color=GRIS, stroke_width=1.5).move_to(filas)
    return VGroup(caja, filas)


def marca(fila, color=AMARILLO):
    return SurroundingRectangle(fila, color=color, buff=0.08, stroke_width=3)


def carta(txt, color=AZUL, lado=0.55):
    """Tarjetita de un ejemplo de MNIST (un dígito)."""
    c = RoundedRectangle(corner_radius=0.08, width=lado, height=lado * 1.2, fill_color="#1e293b", fill_opacity=1,
                         stroke_color=color, stroke_width=2)
    return VGroup(c, Text(txt, font=MONO, font_size=int(lado * 46), color=WHITE).move_to(c))


def cubo_numeros(filas, cols, lado=0.42, color=AZUL):
    g = VGroup()
    for i in range(filas):
        for j in range(cols):
            sq = Square(lado, stroke_color=color, stroke_width=1.5, fill_color=color, fill_opacity=0.15)
            sq.move_to(RIGHT * j * lado + DOWN * i * lado)
            g.add(sq)
    return g


class Video(Clase):
    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("MP3 · Programació d'IA  ·  Vídeo de repaso", "PyTorch: el entrenamiento paso a paso", "🔥")
        self.decir("Hola Pau. Este vídeo es la continuación del de redes neuronales. Allí entrenábamos con Keras, que lo hace casi todo solo. Hoy vamos a abrir la caja y ver qué pasa por dentro, con PyTorch.")
        self.decir("Como siempre, desde cero y explicando cada palabra rara con un ejemplo de la vida normal.")
        self.limpiar()

        mapa = self.lista([
            ("⏪", "1. Repaso en un minuto"),
            ("🔥", "2. Qué es PyTorch: tensores y GPU"),
            ("📦", "3. Los datos: Dataset y DataLoader"),
            ("🧱", "4. El modelo: una clase con nn.Module"),
            ("🎯", "5. La pérdida y el optimizador"),
            ("🔁", "6. EL BUCLE de entrenamiento, línea a línea"),
            ("📝", "7. Validación: train, eval y no_grad"),
            ("💾", "8. Gráficas, test, guardar y predecir"),
            ("⚖️", "9. PyTorch contra Keras (y JAX)"),
        ], size=26, buff=0.2)
        with self.voz("Este es el plan. Nueve pasos. El más importante es el seis, el bucle de entrenamiento. Si entiendes ese, entiendes la práctica."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.12), run_time=3)
            self.play(Indicate(mapa[5], color=AMARILLO))
        self.limpiar()

        # ---------------- 1. REPASO ----------------
        self.seccion(1, "Repaso en un minuto")
        g, cols, lin = red_neuronal((4, 5, 5, 3), dx=2.0, dy=0.7, radio=0.2)
        g.shift(LEFT * 2.6 + DOWN * 0.2)
        with self.voz("Recuerda: una red neuronal son capas de neuronas. Cada neurona multiplica sus entradas por unos pesos, suma, y decide cuánto se enciende."):
            self.play(FadeIn(g))
        pasos = VGroup(
            T("1. Adivina (forward)", 26, color=AZUL),
            T("2. Mide el error (loss)", 26, color=ROJO),
            T("3. Culpa hacia atrás (backward)", 26, color=NARANJA),
            T("4. Corrige pesos (optimizador)", 26, color=VERDE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(RIGHT * 3.6 + DOWN * 0.1)
        with self.voz("Aprender son cuatro pasos que se repiten miles de veces. Adivinar, medir el error, repartir la culpa hacia atrás y corregir los pesos."):
            self.play(LaggedStart(*[c.animate(rate_func=there_and_back).set_fill(AZUL, opacity=0.9) for c in cols], lag_ratio=0.3), FadeIn(pasos[0]), run_time=1.5)
            self.play(FadeIn(pasos[1]))
            self.play(LaggedStart(*[c.animate(rate_func=there_and_back).set_fill(ROJO, opacity=0.9) for c in reversed(cols)], lag_ratio=0.3), FadeIn(pasos[2]), run_time=1.5)
            self.play(lin.animate.set_color(VERDE), FadeIn(pasos[3]))
        self.limpiar()
        mn = VGroup(E("✍️", 70), T("MNIST: fotos de números escritos a mano", 28),
                    T("28 × 28 píxeles = 784 números por foto", 28, color=AMARILLO),
                    T("10 clases: del 0 al 9", 28, color=AZUL)).arrange(DOWN, buff=0.3).shift(UP * 0.5)
        with self.voz("Y el dataset es el mismo, MNIST: fotos de números escritos a mano, de veintiocho por veintiocho píxeles, o sea, setecientos ochenta y cuatro números por foto. Y diez clases posibles, del cero al nueve."):
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in mn], lag_ratio=0.4), run_time=2.5)
        self.limpiar()
        boton = VGroup(Circle(radius=0.9, fill_color=VERDE, fill_opacity=0.8, stroke_color=WHITE),
                       Text("fit()", font=MONO, font_size=34, color=BLACK)).shift(LEFT * 3.5)
        tk = T("Keras: un botón y lo hace todo", 26, color=VERDE).next_to(boton, DOWN, buff=0.3)
        caja = Square(2.2, color=NARANJA, fill_color="#1e293b", fill_opacity=1).shift(RIGHT * 3.3)
        dentro = VGroup(*[T(t, 22) for t in ["zero_grad", "forward", "loss", "backward", "step"]]).arrange(DOWN, buff=0.12).move_to(caja)
        tp = T("PyTorch: lo escribes tú", 26, color=NARANJA).next_to(caja, DOWN, buff=0.3)
        with self.voz("En Keras, todo eso estaba escondido dentro de un solo botón: model punto fit. Pulsabas y entrenaba."):
            self.play(FadeIn(boton, scale=0.7), Write(tk))
            self.play(boton.animate.scale(0.9), rate_func=there_and_back, run_time=0.6)
        with self.voz("En PyTorch, ese botón no existe. Tienes que escribir tú cada paso. Es más trabajo, pero así ves y controlas lo que pasa por dentro."):
            self.play(FadeIn(caja), Write(tp))
            self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.2) for d in dentro], lag_ratio=0.3), run_time=2)
        self.limpiar()

        # ---------------- 2. PYTORCH, TENSOR, GPU ----------------
        self.seccion(2, "Qué es PyTorch: tensores y GPU")
        auto = VGroup(E("🚗", 100), T("Keras = coche automático", 28, color=VERDE)).arrange(DOWN, buff=0.3).shift(LEFT * 3.3)
        manual = VGroup(E("🏎️", 100), T("PyTorch = coche con marchas", 28, color=NARANJA)).arrange(DOWN, buff=0.3).shift(RIGHT * 3.3)
        with self.voz("PyTorch es una librería para hacer deep learning, creada por Meta, la empresa de Facebook. Es como conducir un coche con marchas: tú decides cuándo cambiar. Keras es el coche automático: más cómodo, pero controlas menos."):
            self.play(FadeIn(auto, shift=RIGHT * 0.3))
            self.play(FadeIn(manual, shift=LEFT * 0.3))
        self.decir("PyTorch es el favorito de los investigadores, justo por ese control. Y la buena noticia: las ideas son exactamente las mismas que ya conoces.")
        self.limpiar()

        # tensor
        t0 = VGroup(Square(0.5, stroke_color=AZUL, fill_color=AZUL, fill_opacity=0.2), T("7", 26)).shift(LEFT * 5.3 + UP * 0.4)
        t1 = cubo_numeros(1, 4).move_to(LEFT * 2.8 + UP * 0.4)
        t2 = cubo_numeros(4, 4).move_to(RIGHT * 0.6 + UP * 0.4)
        t3a = cubo_numeros(4, 4, color=MORADO).move_to(RIGHT * 4.4 + UP * 0.4)
        t3 = VGroup(*[t3a.copy().shift((UP + RIGHT) * 0.18 * k).set_stroke(opacity=1 - 0.25 * k) for k in (2, 1, 0)])
        nombres = VGroup(T("un número", 22, color=GRIS).next_to(t0, DOWN, buff=0.5),
                         T("una lista", 22, color=GRIS).next_to(t1, DOWN, buff=0.5),
                         T("una tabla", 22, color=GRIS).next_to(t2, DOWN, buff=0.3),
                         T("un cubo", 22, color=GRIS).next_to(t3, DOWN, buff=0.3))
        with self.voz("La pieza básica de PyTorch es el tensor. Un tensor es una caja de números. Puede ser un solo número, una lista, una tabla, o un cubo de números."):
            self.play(FadeIn(t0), FadeIn(nombres[0]))
            self.play(FadeIn(t1), FadeIn(nombres[1]))
            self.play(FadeIn(t2), FadeIn(nombres[2]))
            self.play(FadeIn(t3), FadeIn(nombres[3]))
        forma = T("Un lote de fotos MNIST:  [64, 1, 28, 28]", 28, color=AMARILLO).shift(DOWN * 1.9)
        with self.voz("Por ejemplo, un grupo de sesenta y cuatro fotos de MNIST es un tensor con esta forma: sesenta y cuatro fotos, un color, porque es gris, veintiocho filas y veintiocho columnas."):
            self.play(Write(forma))
        self.limpiar()
        ft = self.ficha("Tensor", "Una caja de números con varias dimensiones. Como un array de NumPy, pero puede vivir en la GPU y apuntar sus cuentas.", "🧊", AZUL).shift(UP * 1.4)
        fa = self.ficha("Autograd", "El tensor apunta en una libreta todas las cuentas que hace. Así luego PyTorch puede repartir la culpa hacia atrás solo.", "📒", NARANJA).shift(DOWN * 1.5)
        with self.voz("Un tensor se parece a un array de NumPy, pero con dos superpoderes. El primero: puede vivir en la tarjeta gráfica."):
            self.play(FadeIn(ft, shift=UP))
        with self.voz("El segundo se llama autograd. El tensor va apuntando en una libretita todas las cuentas que se le hacen. Gracias a esa libreta, PyTorch puede calcular solo la culpa de cada peso cuando toque."):
            self.play(FadeIn(fa, shift=UP))
        self.limpiar()

        # CPU vs GPU
        tc = T("CPU: pocos cocineros muy listos", 26, color=AZUL).shift(LEFT * 3.4 + UP * 2.2)
        tg = T("GPU: miles de ayudantes a la vez", 26, color=VERDE).shift(RIGHT * 3.4 + UP * 2.2)
        cpu = VGroup(*[Square(0.75, stroke_color=AZUL, fill_color=AZUL, fill_opacity=0.15) for _ in range(4)]).arrange_in_grid(2, 2, buff=0.2).shift(LEFT * 3.4 + UP * 0.2)
        gpu = VGroup(*[Square(0.2, stroke_color=VERDE, stroke_width=1, fill_color=VERDE, fill_opacity=0.15) for _ in range(144)]).arrange_in_grid(12, 12, buff=0.05).shift(RIGHT * 3.4 + UP * 0.2)
        with self.voz("Ahora, ¿dónde se hacen las cuentas? El procesador normal del ordenador, la CPU, es como una cocina con pocos cocineros muy listos. Hacen cualquier cosa, pero de pocas en pocas."):
            self.play(Write(tc), FadeIn(cpu))
            for _ in range(2):
                self.play(LaggedStart(*[q.animate(rate_func=there_and_back).set_fill(AZUL, opacity=0.9) for q in cpu], lag_ratio=0.8), run_time=1.4)
        with self.voz("La GPU, la tarjeta gráfica, es como tener miles de ayudantes que solo saben hacer cuentas sencillas, pero todos a la vez. Y entrenar una red es justo eso: millones de multiplicaciones sencillas."):
            self.play(Write(tg), FadeIn(gpu))
            for _ in range(3):
                self.play(*[q.animate(rate_func=there_and_back).set_fill(VERDE, opacity=0.9) for q in gpu], run_time=0.6)
        self.limpiar()
        lineas = [
            "device = 'cuda' if torch.cuda.is_available() else 'cpu'",
            "model = model.to(device)",
            "xb, yb = xb.to(device), yb.to(device)",
        ]
        c = codigo(lineas, 24).shift(UP * 1.5)
        fl = c[1]
        self.play(FadeIn(c))
        expl = [
            ([0], "En el código, primero se mira qué hay. Si hay tarjeta gráfica, usamos cuda. Si no, la cpu. Cuda es el nombre de la tecnología de NVIDIA para hacer cuentas en sus tarjetas gráficas."),
            ([1, 2], "Y luego, punto to device: mover el modelo y los datos allí. Punto to significa: llévalo a."),
        ]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[fl[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        chef = VGroup(E("🧑‍🍳", 70), T("modelo en la GPU", 22, color=VERDE)).arrange(DOWN, buff=0.15).shift(LEFT * 2.5 + DOWN * 1.1)
        ingr = VGroup(E("🥕", 60), T("datos en la CPU", 22, color=ROJO)).arrange(DOWN, buff=0.15).shift(RIGHT * 2.5 + DOWN * 1.1)
        err = T("¡Error!", 30, color=ROJO).shift(DOWN * 1)
        with self.voz("Regla de oro: el modelo y los datos tienen que estar en el mismo sitio. Es como un cocinero en una cocina y los ingredientes en otra casa: no puede cocinar. Si no, PyTorch da error."):
            self.play(FadeIn(chef), FadeIn(ingr))
            self.play(Write(err))
            self.play(FadeOut(err), ingr.animate.shift(LEFT * 3.2), run_time=1.2)
        self.limpiar()

        # ---------------- 3. DATASET Y DATALOADER ----------------
        self.seccion(3, "Los datos: Dataset y DataLoader")
        libro = E("📚", 100).shift(LEFT * 4.6 + UP * 0.5)
        fd = self.ficha("Dataset", "El libro de ejercicios: guarda todos los ejemplos y te da el que pidas, la foto y su etiqueta.", "📚", AZUL).scale(0.8).shift(RIGHT * 1.6 + UP * 1.2)
        with self.voz("Los datos se manejan con dos piezas. La primera es el Dataset. Es como el libro de ejercicios: tiene todas las fotos y, si le pides la número cinco, te da la foto y su etiqueta."):
            self.play(FadeIn(libro), FadeIn(fd, shift=LEFT))
        fdl = self.ficha("DataLoader", "El repartidor: baraja el libro y te va dando los ejemplos en lotes, por ejemplo de 64 en 64.", "🚚", NARANJA).scale(0.8).shift(RIGHT * 1.6 + DOWN * 1.3)
        with self.voz("La segunda es el DataLoader. Es el repartidor: coge el libro, lo baraja, y te va dando los ejemplos en paquetitos, por ejemplo de sesenta y cuatro en sesenta y cuatro."):
            self.play(FadeIn(fdl, shift=LEFT))
        self.limpiar()
        digitos = "730518926413"
        cartas = VGroup(*[carta(d) for d in digitos]).arrange(RIGHT, buff=0.15).shift(UP * 1.6)
        tit = T("shuffle=True: barajar", 28, color=AMARILLO).shift(UP * 2.6 + RIGHT * 3)
        with self.voz("Mira. Aquí hay doce ejemplos. Primero, el DataLoader los baraja, como un mazo de cartas. Eso es shuffle igual a true."):
            self.play(LaggedStart(*[FadeIn(cc, shift=DOWN * 0.2) for cc in cartas], lag_ratio=0.05))
            self.play(Write(tit))
            orden = [5, 2, 9, 0, 11, 7, 3, 10, 1, 6, 8, 4]
            destino = [cartas[k].get_center() for k in range(12)]
            self.play(*[cartas[orden[k]].animate.move_to(destino[k]) for k in range(12)], run_time=1.5, path_arc=PI / 3)
        nuevo = [cartas[orden[k]] for k in range(12)]
        lotes = VGroup()
        cols3 = [ROJO, VERDE, MORADO]
        for b in range(3):
            lotes.add(VGroup(*nuevo[b * 4:(b + 1) * 4]))
        tl = T("batch_size=4: lotes de 4", 28, color=AMARILLO).shift(DOWN * 0.1 + RIGHT * 3)
        with self.voz("Después los reparte en lotes. Aquí, de cuatro en cuatro: tres lotes. Cada lote es un batch."):
            self.play(Write(tl))
            self.play(*[lotes[b].animate.arrange(RIGHT, buff=0.08).move_to(LEFT * 4.3 + RIGHT * b * 3.6 + DOWN * 1.2) for b in range(3)], run_time=1.5)
            self.play(*[lotes[b][k][0].animate.set_stroke(cols3[b], width=4) for b in range(3) for k in range(4)])
        self.limpiar()
        cuenta = VGroup(T("60.000 fotos de train  →  54.000 para estudiar + 6.000 de validación", 26),
                        T("54.000 ÷ 64 por lote  ≈  844 lotes por época", 30, color=AMARILLO),
                        T("Test: 10.000 fotos aparte, para el examen final", 26, color=ROJO)).arrange(DOWN, buff=0.45).shift(UP * 0.6)
        with self.voz("En la práctica: de las sesenta mil fotos de entrenamiento, separamos unas seis mil para validación, el examen de prueba. Quedan cincuenta y cuatro mil para estudiar."):
            self.play(FadeIn(cuenta[0]))
        with self.voz("Con lotes de sesenta y cuatro, son unos ochocientos cuarenta y cuatro lotes en cada época. O sea, ochocientas cuarenta y cuatro correcciones de los pesos por cada vuelta al libro. Y las diez mil de test quedan guardadas para el final."):
            self.play(Write(cuenta[1]))
            self.play(FadeIn(cuenta[2]))
        self.limpiar()
        porque = VGroup(E("🃏", 80), T("¿Por qué barajar solo el train?", 32, color=AMARILLO)).arrange(RIGHT, buff=0.4).shift(UP * 1.6)
        r1 = T("Train: si siempre van en el mismo orden, la red aprende el orden.", 26).shift(UP * 0.2)
        r2 = T("Validación y test: no aprende de ellos, el orden da igual.", 26).shift(DOWN * 0.6)
        with self.voz("Pregunta del enunciado: ¿por qué barajamos el entrenamiento y no la validación ni el test? Porque si los ejemplos para estudiar vienen siempre en el mismo orden, por ejemplo todos los ceros juntos, la red se acostumbra a ese orden y aprende peor."):
            self.play(FadeIn(porque))
            self.play(FadeIn(r1))
        with self.voz("En validación y test no aprende nada, solo se le pone nota. La nota es la misma en cualquier orden, así que no hace falta barajar."):
            self.play(FadeIn(r2))
        self.limpiar()
        lineas = [
            "transform = transforms.Compose([transforms.ToTensor(),",
            "                                transforms.Normalize((0.13,), (0.31,))])",
            "train_ds = datasets.MNIST('data', train=True, transform=transform)",
            "train_loader = DataLoader(train_ds, batch_size=64, shuffle=True)",
            "val_loader   = DataLoader(val_ds, batch_size=64, shuffle=False)",
        ]
        c = codigo(lineas, 20).shift(UP * 0.8)
        fl = c[1]
        self.play(FadeIn(c))
        expl = [
            ([0, 1], "Así se ve en código. Transforms prepara cada foto: ToTensor la convierte en tensor con números de cero a uno, y Normalize la centra, igual que normalizábamos en Keras."),
            ([2], "datasets punto MNIST descarga el libro de ejercicios. Viene ya hecho en una librería que se llama torchvision."),
            ([3, 4], "Y los DataLoader: el de entrenamiento, barajado. El de validación, sin barajar."),
        ]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[fl[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()

        # ---------------- 4. MODELO ----------------
        self.seccion(4, "El modelo: una clase con nn.Module")
        plano = VGroup(E("📐", 90), T("Clase = el plano", 26, color=AZUL)).arrange(DOWN, buff=0.2).shift(LEFT * 3.5)
        casas = VGroup(*[E("🏠", 60) for _ in range(3)]).arrange(RIGHT, buff=0.3).shift(RIGHT * 3 + UP * 0.3)
        tcasa = T("Objetos = las casas construidas", 26, color=VERDE).next_to(casas, DOWN, buff=0.3)
        with self.voz("En PyTorch, el modelo se escribe como una clase de Python. Una clase es como el plano de una casa: dice cómo es. Y con ese plano puedes construir las casas que quieras. Cada casa es un objeto."):
            self.play(FadeIn(plano))
            self.play(LaggedStart(*[TransformFromCopy(plano[0], c) for c in casas], lag_ratio=0.3), Write(tcasa), run_time=2)
        self.limpiar()
        fm = self.ficha("nn.Module (heredar)", "La plantilla de PyTorch para redes. Tu clase «hereda» de ella: recibe gratis todo lo que ya sabe hacer, como guardar o moverse a la GPU.", "🧬", MORADO)
        with self.voz("Nuestra clase hereda de nn punto Module. Heredar significa que recibe gratis todo lo que ya sabe hacer esa plantilla de PyTorch: guardar los pesos, moverse a la GPU, y mucho más. Como heredar la casa de tus abuelos, con muebles incluidos."):
            self.play(FadeIn(fm, shift=UP))
        self.limpiar()
        lineas = [
            "class Red(nn.Module):",
            "    def __init__(self):",
            "        super().__init__()",
            "        self.aplanar = nn.Flatten()",
            "        self.capas = nn.Sequential(",
            "            nn.Linear(784, 128), nn.ReLU(),",
            "            nn.Linear(128, 64), nn.ReLU(),",
            "            nn.Linear(64, 10))",
            "",
            "    def forward(self, x):",
            "        return self.capas(self.aplanar(x))",
        ]
        c = codigo(lineas, 21).to_edge(LEFT, buff=0.4).shift(UP * 0.5)
        fl = c[1]
        self.play(FadeIn(c))
        dib = VGroup()
        tamanos = [("784", AZUL), ("128", MORADO), ("64", MORADO), ("10", VERDE)]
        for k, (n, col) in enumerate(tamanos):
            h = [2.6, 1.8, 1.2, 0.7][k]
            r = RoundedRectangle(corner_radius=0.1, width=0.55, height=h, stroke_color=col, fill_color=col, fill_opacity=0.3)
            dib.add(VGroup(r, T(n, 20, color=col).next_to(r, DOWN, buff=0.1)))
        dib.arrange(RIGHT, buff=0.55).shift(RIGHT * 4.3 + UP * 0.6)
        flechas = VGroup(*[Arrow(a[0].get_right(), b[0].get_left(), buff=0.05, stroke_width=3, color=GRIS, max_tip_length_to_length_ratio=0.3) for a, b in zip(dib[:-1], dib[1:])])
        expl = [
            ([1, 2], "Te lo explico línea a línea. Init es la parte donde se preparan las piezas, como sacar las piezas de Lego de la caja. Super init es la línea obligatoria que activa la herencia."),
            ([3], "Flatten, aplanar: convierte la foto de veintiocho por veintiocho en una tira de setecientos ochenta y cuatro números."),
            ([5], "nn punto Linear setecientos ochenta y cuatro, ciento veintiocho: una capa densa, igual que Dense en Keras, que recibe setecientos ochenta y cuatro números y tiene ciento veintiocho neuronas. Después, ReLU, que apaga los negativos."),
            ([6], "Otra capa oculta, de ciento veintiocho a sesenta y cuatro neuronas, con su ReLU."),
            ([7], "Y la capa de salida: diez neuronas, una por cada dígito. Fíjate: sin softmax. Ahora te cuento por qué."),
            ([9, 10], "Forward, hacia delante, dice el camino de los datos: primero aplanar, luego pasar por las capas. Es lo que pasa cuando haces una predicción."),
        ]
        m = None
        for k, (idx, texto) in enumerate(expl):
            nm = marca(VGroup(*[fl[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
                if k == 1:
                    self.play(FadeIn(dib[0]))
                if k == 2:
                    self.play(GrowArrow(flechas[0]), FadeIn(dib[1]))
                if k == 3:
                    self.play(GrowArrow(flechas[1]), FadeIn(dib[2]))
                if k == 4:
                    self.play(GrowArrow(flechas[2]), FadeIn(dib[3]))
                if k == 5:
                    pul = Dot(dib[0].get_center(), radius=0.15, color=AMARILLO)
                    self.play(FadeIn(pul))
                    for d in dib[1:]:
                        self.play(pul.animate.move_to(d[0].get_center()), run_time=0.5)
                    self.play(FadeOut(pul))
        self.limpiar()
        logs = ["0,3", "−1,2", "0,8", "1,1", "−0,5", "0,2", "−2,0", "4,5", "0,9", "1,5"]
        celdas = VGroup(*[VGroup(Rectangle(width=1.05, height=0.6, stroke_color=GRIS, fill_color="#1e293b", fill_opacity=1),
                                 T(v, 22)) for v in logs]).arrange(RIGHT, buff=0.08).shift(UP * 1.6)
        for cc in celdas:
            cc[1].move_to(cc[0])
        idx = VGroup(*[T(str(i), 20, color=GRIS).next_to(celdas[i], UP, buff=0.1) for i in range(10)])
        with self.voz("La salida de la red son diez números en bruto, uno por dígito. Se llaman logits. Son como puntuaciones: cuanto más alto, más cree la red que es ese número. Aquí el más alto es el del siete."):
            self.play(FadeIn(celdas), FadeIn(idx))
            self.play(Indicate(celdas[7], color=VERDE))
        flog = self.ficha("Logits", "Las puntuaciones en bruto que salen de la última capa. Todavía no son porcentajes: pueden ser negativos.", "🔢", AMARILLO).scale(0.8).shift(DOWN * 1.0)
        with self.voz("Todavía no son porcentajes: pueden ser negativos y no suman cien. Para convertirlos en porcentajes está softmax, pero no lo ponemos en el modelo porque la función de error ya lo hace por dentro."):
            self.play(FadeIn(flog, shift=UP))
        self.limpiar()
        crea = codigo(["model = Red().to(device)"], 30)
        with self.voz("Y para construir la casa a partir del plano: model igual a Red, y la llevamos al dispositivo. Ya tenemos la red, con pesos al azar, sin saber nada."):
            self.play(FadeIn(crea))
        self.limpiar()

        # ---------------- 5. PÉRDIDA Y OPTIMIZADOR ----------------
        self.seccion(5, "La pérdida y el optimizador")
        lin_l = codigo(["criterio = nn.CrossEntropyLoss()"], 28).shift(UP * 1.9)
        with self.voz("Ahora, la nota de error. Para clasificar entre varias clases se usa CrossEntropyLoss, entropía cruzada. Mide cuánto se sorprende la red con la respuesta correcta."):
            self.play(FadeIn(lin_l))
        ejs = VGroup()
        for k, (p, l, col, txt) in enumerate([(0.9, "0,1", VERDE, "Era un 7 y la red\ndaba 90% al 7"), (0.1, "2,3", ROJO, "Era un 7 y la red\nsolo daba 10% al 7")]):
            barra_f = Rectangle(width=0.8, height=2.0, stroke_color=GRIS)
            barra = Rectangle(width=0.8, height=2.0 * p, fill_color=col, fill_opacity=0.9, stroke_width=0).align_to(barra_f, DOWN)
            pct = T(f"{int(p*100)}%", 24).next_to(barra_f, UP, buff=0.1)
            desc = VGroup(*[T(x, 22) for x in txt.split("\n")]).arrange(DOWN, buff=0.05).next_to(barra_f, LEFT, buff=0.3)
            loss = T(f"loss = {l}", 30, color=col).next_to(barra_f, RIGHT, buff=0.4)
            ejs.add(VGroup(barra_f, barra, pct, desc, loss))
        ejs.arrange(RIGHT, buff=1.2).shift(DOWN * 0.6)
        with self.voz("Si la foto era un siete y la red estaba segura, noventa por ciento al siete, la pérdida es pequeñita: cero coma uno."):
            self.play(FadeIn(ejs[0][0], ejs[0][3]), GrowFromEdge(ejs[0][1], DOWN), FadeIn(ejs[0][2]))
            self.play(Write(ejs[0][4]))
        with self.voz("Si solo le daba un diez por ciento al siete, la pérdida es grande: dos coma tres. Cuanto más segura está de la respuesta buena, menor es el error."):
            self.play(FadeIn(ejs[1][0], ejs[1][3]), GrowFromEdge(ejs[1][1], DOWN), FadeIn(ejs[1][2]))
            self.play(Write(ejs[1][4]))
        self.limpiar()
        fl1 = self.ficha("Loss vs accuracy", "La loss es la nota fina que usa la red para corregirse (cuánto se equivoca). La accuracy es el % de aciertos, para que lo leamos nosotros.", "🎯", ROJO)
        with self.voz("Otra pregunta del enunciado: ¿qué diferencia hay entre la pérdida y la accuracy? La pérdida es una nota fina, que dice cuánto se equivoca y en qué dirección corregir. La usa la red para aprender. La accuracy solo cuenta aciertos: es para que la leamos nosotros."):
            self.play(FadeIn(fl1, shift=UP))
        self.limpiar()
        lin_o = codigo(["optimizer = torch.optim.Adam(model.parameters(), lr=0.001)"], 24).shift(UP * 1.6)
        fl = lin_o[1][0]
        with self.voz("Y el optimizador, el entrenador que corrige los pesos. Usamos Adam, el mismo que en Keras."):
            self.play(FadeIn(lin_o))
        botones = VGroup(*[VGroup(Circle(radius=0.28, color=NARANJA, stroke_width=3), Line(ORIGIN, UP * 0.25, color=NARANJA, stroke_width=4))
                           for _ in range(8)]).arrange(RIGHT, buff=0.35).shift(DOWN * 0.3)
        tb = T("model.parameters() = todos los botones (pesos) de la red", 26, color=NARANJA).next_to(botones, DOWN, buff=0.35)
        with self.voz("Model punto parameters le da la lista de todos los pesos de la red, todos los botones que puede girar."):
            self.play(LaggedStart(*[FadeIn(b, scale=0.5) for b in botones], lag_ratio=0.08), Write(tb))
            self.play(*[Rotate(b[1], angle=(-1) ** k * 0.6, about_point=b[0].get_center()) for k, b in enumerate(botones)])
        tlr = T("lr = 0.001: el tamaño de cada giro (learning rate)", 26, color=AMARILLO).next_to(tb, DOWN, buff=0.3)
        with self.voz("Y lr es el learning rate, el tamaño del paso. Cero coma cero cero uno es el valor típico para Adam: pasitos pequeños, pero seguros."):
            self.play(Write(tlr))
        self.limpiar()

        # ---------------- 6. EL BUCLE ----------------
        self.seccion(6, "EL BUCLE de entrenamiento, línea a línea")
        self.decir("Ahora sí. Esto es el corazón de PyTorch, lo que en Keras estaba escondido dentro de fit. Míralo despacio.")
        lineas = [
            "for epoca in range(10):",
            "    model.train()",
            "    for xb, yb in train_loader:",
            "        xb, yb = xb.to(dev), yb.to(dev)",
            "        optimizer.zero_grad()",
            "        salida = model(xb)",
            "        loss = criterio(salida, yb)",
            "        loss.backward()",
            "        optimizer.step()",
        ]
        c = codigo(lineas, 20).to_edge(LEFT, buff=0.3).shift(UP * 0.55)
        fl = c[1]
        self.play(FadeIn(c))
        # panel derecho
        g, cols, lin = red_neuronal((3, 4, 4, 3), dx=1.05, dy=0.55, radio=0.14)
        g.move_to(RIGHT * 3.6 + UP * 1.2)
        epo = T("Época 1 / 10", 24, color=AMARILLO).move_to(RIGHT * 3.6 + UP * 2.75)
        pizarra = RoundedRectangle(corner_radius=0.15, width=2.4, height=1.4, stroke_color=NARANJA, fill_color="#1e293b", fill_opacity=1).move_to(RIGHT * 2.3 + DOWN * 1.3)
        tpiz = T("libreta de culpas", 18, color=NARANJA).next_to(pizarra, UP, buff=0.08)
        lossbox = VGroup(T("loss", 22, color=GRIS), T("—", 34, color=WHITE)).arrange(DOWN, buff=0.1).move_to(RIGHT * 5.3 + DOWN * 1.3)
        with self.voz("Línea uno: for época in range diez. Repite todo diez veces: diez vueltas al libro, diez épocas."):
            m = marca(fl[0])
            self.play(Create(m), FadeIn(epo), FadeIn(g))
        modo = T("🏋 modo entrenamiento", 20, color=VERDE).next_to(g, DOWN, buff=0.15)
        modo = VGroup(E("🏋️", 26), T("modo entrenamiento", 20, color=VERDE)).arrange(RIGHT, buff=0.15).next_to(g, DOWN, buff=0.15)
        with self.voz("Model punto train: pone la red en modo entrenamiento. Luego veremos por qué importa."):
            self.play(Transform(m, marca(fl[1])), FadeIn(modo))
        lote = VGroup(*[carta(d, lado=0.38) for d in "7210"]).arrange(RIGHT, buff=0.06).next_to(g, LEFT, buff=0.25)
        lote.shift(UP * 0.2)
        with self.voz("For xb, yb in train loader: el repartidor nos da un lote. xb son las fotos del lote, y yb sus etiquetas, las respuestas correctas. La b es de batch, lote."):
            self.play(Transform(m, marca(fl[2])))
            self.play(FadeIn(lote, shift=RIGHT * 0.5))
        with self.voz("La siguiente línea mueve el lote al mismo sitio que el modelo, a la GPU si la hay. Ya lo conoces."):
            self.play(Transform(m, marca(fl[3])))
            self.play(lote.animate.shift(RIGHT * 0.1), rate_func=there_and_back)
        self.play(FadeIn(pizarra), FadeIn(tpiz), FadeIn(lossbox))
        rayas = VGroup(*[Line(LEFT * 0.35, RIGHT * 0.35, color=NARANJA, stroke_width=3).shift(UP * (0.35 - 0.23 * k)) for k in range(4)]).move_to(pizarra)
        self.add(rayas)
        with self.voz("Paso uno: optimizer punto zero grad. Borra la libreta de las culpas. Ojo: PyTorch, si no la borras, va sumando las culpas nuevas encima de las del lote anterior, y las correcciones salen mal. Es como borrar la pizarra antes de la siguiente cuenta."):
            self.play(Transform(m, marca(fl[4], ROJO)))
            self.play(FadeOut(rayas, shift=RIGHT * 0.3), run_time=1.2)
        with self.voz("Paso dos: salida igual a model de xb. Es el forward: las fotos pasan por la red, de izquierda a derecha, y sale su respuesta, los logits."):
            self.play(Transform(m, marca(fl[5], AZUL)))
            self.play(lote.animate.scale(0.6).move_to(cols[0]).set_opacity(0), run_time=0.8)
            self.play(LaggedStart(*[cc.animate(rate_func=there_and_back).set_fill(AZUL, opacity=0.9) for cc in cols], lag_ratio=0.35), run_time=1.8)
        with self.voz("Paso tres: loss igual a criterio de salida y yb. Compara las respuestas de la red con las correctas y saca la nota de error."):
            self.play(Transform(m, marca(fl[6], ROJO)))
            self.play(Transform(lossbox[1], T("2,31", 34, color=ROJO).move_to(lossbox[1])))
        rayas2 = VGroup(*[Line(LEFT * 0.35, RIGHT * 0.35, color=NARANJA, stroke_width=3).shift(UP * (0.35 - 0.23 * k)) for k in range(4)]).move_to(pizarra)
        with self.voz("Paso cuatro: loss punto backward. Backward significa hacia atrás. Es la retropropagación: reparte la culpa del error hacia atrás, por toda la red, y apunta en la libreta cuánta culpa tiene cada peso. Esas culpas se llaman gradientes."):
            self.play(Transform(m, marca(fl[7], NARANJA)))
            self.play(LaggedStart(*[cc.animate(rate_func=there_and_back).set_fill(NARANJA, opacity=0.9) for cc in reversed(cols)], lag_ratio=0.35), lin.animate.set_color(NARANJA), run_time=1.8)
            self.play(LaggedStart(*[Create(r) for r in rayas2], lag_ratio=0.3))
        with self.voz("Paso cinco: optimizer punto step. Step es un paso. El optimizador lee la libreta y gira cada botón un poquito, en la dirección que reduce el error. Ahora la red es un pelín más lista."):
            self.play(Transform(m, marca(fl[8], VERDE)))
            self.play(lin.animate.set_color(VERDE), run_time=1)
            self.play(lin.animate.set_color(GRIS), run_time=0.6)
        perdidas = ["1,74", "1,12", "0,63", "0,35"]
        with self.voz("Y vuelta a empezar con el siguiente lote: borrar, adivinar, medir, culpar y corregir. Lote tras lote, la pérdida va bajando."):
            for k, pv in enumerate(perdidas):
                self.play(Transform(m, marca(fl[4], ROJO)), FadeOut(rayas2), run_time=0.25)
                self.play(Transform(m, marca(fl[5], AZUL)), LaggedStart(*[cc.animate(rate_func=there_and_back).set_fill(AZUL, opacity=0.9) for cc in cols], lag_ratio=0.2), run_time=0.45)
                self.play(Transform(m, marca(fl[6], ROJO)), Transform(lossbox[1], T(pv, 34, color=ROJO if k < 2 else VERDE).move_to(lossbox[1])), run_time=0.3)
                rayas2 = VGroup(*[Line(LEFT * 0.35, RIGHT * 0.35, color=NARANJA, stroke_width=3).shift(UP * (0.35 - 0.23 * j)) for j in range(4)]).move_to(pizarra)
                self.play(Transform(m, marca(fl[7], NARANJA)), FadeIn(rayas2), run_time=0.3)
                self.play(Transform(m, marca(fl[8], VERDE)), lin.animate(rate_func=there_and_back).set_color(VERDE), run_time=0.35)
        with self.voz("Cuando se acaban los ochocientos cuarenta y cuatro lotes, termina la época, y empieza la siguiente."):
            self.play(Transform(m, marca(fl[0])), Transform(epo, T("Época 2 / 10", 24, color=AMARILLO).move_to(epo)))
        self.limpiar()
        receta = VGroup(*[T(x, 34, color=c, weight=BOLD) for x, c in
                          [("zero_grad", ROJO), ("forward", AZUL), ("loss", ROJO), ("backward", NARANJA), ("step", VERDE)]])
        receta.arrange(RIGHT, buff=0.7).shift(UP * 0.6)
        if receta.width > 12.4:
            receta.scale_to_fit_width(12.4)
        flr = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.1, stroke_width=3, color=GRIS, max_tip_length_to_length_ratio=0.3) for a, b in zip(receta[:-1], receta[1:])])
        sub = VGroup(*[T(x, 20, color=GRIS).next_to(r, DOWN, buff=0.25) for x, r in
                       zip(["borrar", "adivinar", "medir", "culpar", "corregir"], receta)])
        vuelta = CurvedArrow(receta[-1].get_bottom() + DOWN * 0.7, receta[0].get_bottom() + DOWN * 0.7, angle=-TAU / 6, color=AMARILLO)
        with self.voz("Esta es la receta para memorizar. Zero grad, forward, loss, backward, step. En castellano: borrar, adivinar, medir, culpar y corregir. Repítela un par de veces y ya no se te olvida."):
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in receta], lag_ratio=0.3), Create(flr), run_time=2.5)
            self.play(FadeIn(sub))
            self.play(Create(vuelta))
        acum = T("Además, en cada lote se suma la loss y los aciertos, para tener la nota de la época.", 24, color=GRIS).shift(DOWN * 2.1)
        with self.voz("Y además, en cada lote se va sumando la pérdida y los aciertos, para saber al final de la época qué nota media ha sacado."):
            self.play(FadeIn(acum))
        self.limpiar()

        # ---------------- 7. VALIDACIÓN ----------------
        self.seccion(7, "Validación: train, eval y no_grad")
        cajas = VGroup()
        for txt, sub_t, col, e in [("Train", "estudiar", AZUL, "📖"), ("Validación", "examen de prueba", NARANJA, "📝"), ("Test", "examen final", ROJO, "🎓")]:
            r = RoundedRectangle(corner_radius=0.2, width=3.5, height=2.4, stroke_color=col, fill_color="#1e293b", fill_opacity=1)
            cont = VGroup(E(e, 60), T(txt, 30, color=col, weight=BOLD), T(sub_t, 22, color=GRIS)).arrange(DOWN, buff=0.15).move_to(r)
            cajas.add(VGroup(r, cont))
        cajas.arrange(RIGHT, buff=0.5).shift(UP * 0.4)
        with self.voz("Recuerda los tres grupos de datos. Train, para estudiar: de aquí aprende. Validación, el examen de prueba: lo miramos al final de cada época para ver si va bien o si empieza a memorizar."):
            self.play(FadeIn(cajas[0], shift=UP * 0.2))
            self.play(FadeIn(cajas[1], shift=UP * 0.2))
        with self.voz("Y test, el examen final, como la selectividad: solo se mira una vez, al final de todo. Ni para entrenar, ni para decidir nada."):
            self.play(FadeIn(cajas[2], shift=UP * 0.2))
        nota = T("Con validación y test NUNCA se corrigen los pesos", 26, color=AMARILLO).shift(DOWN * 1.6)
        with self.voz("Con la validación nunca se tocan los pesos. Si la red aprendiera de ella, dejaría de ser un examen de prueba justo: sería hacer trampa."):
            self.play(Write(nota))
        self.limpiar()
        lineas = [
            "model.eval()",
            "with torch.no_grad():",
            "    for xb, yb in val_loader:",
            "        xb, yb = xb.to(dev), yb.to(dev)",
            "        salida = model(xb)",
            "        loss = criterio(salida, yb)",
            "        aciertos += (salida.argmax(1) == yb).sum()",
        ]
        c = codigo(lineas, 21).shift(UP * 1.0)
        fl = c[1]
        self.play(FadeIn(c))
        expl = [
            ([0], "Este es el bucle de validación. Model punto eval: pone la red en modo examen."),
            ([1], "With torch punto no grad: mientras dure este bloque, no apuntes nada en la libreta de culpas. No vamos a corregir, así que no hace falta. Va más rápido y gasta menos memoria."),
            ([4, 5], "Se hace el forward y se calcula la pérdida, para tener la nota. Pero fíjate: no hay zero grad, ni backward, ni step. Aquí no se aprende."),
            ([6], "Y aquí se cuentan los aciertos: argmax elige el dígito con la puntuación más alta, y se compara con la respuesta correcta."),
        ]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[fl[i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()
        tr = VGroup(E("🏋️", 70), Text("model.train()", font=MONO, font_size=28, color=VERDE), T("Entrenamiento:", 24), T("Dropout apaga neuronas", 22, color=GRIS)).arrange(DOWN, buff=0.2).shift(LEFT * 3.2 + UP * 0.3)
        ev = VGroup(E("🏟️", 70), Text("model.eval()", font=MONO, font_size=28, color=NARANJA), T("Partido de verdad:", 24), T("juegan todas las neuronas", 22, color=GRIS)).arrange(DOWN, buff=0.2).shift(RIGHT * 3.2 + UP * 0.3)
        with self.voz("¿Y para qué sirven train y eval? Algunas capas, como Dropout, se portan distinto. Recuerda: Dropout apaga neuronas al azar mientras entrena, como un entrenamiento de fútbol donde faltan jugadores."):
            self.play(FadeIn(tr))
        with self.voz("En modo eval, el partido de verdad, juegan todas. Si se te olvida poner eval, la nota del examen saldrá rara."):
            self.play(FadeIn(ev))
        self.limpiar()

        # ---------------- 8. GRÁFICAS, TEST, GUARDAR, PREDECIR ----------------
        self.seccion(8, "Gráficas, test, guardar y predecir")
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 0.6, 0.2], x_length=7, y_length=3.8, tips=False,
                  axis_config={"color": GRIS}).shift(LEFT * 1.3 + DOWN * 0.35)
        trc = ax.plot(lambda x: 0.45 * np.exp(-x / 2.2) + 0.03, x_range=[0.3, 10], color=AZUL, stroke_width=5)
        vac = ax.plot(lambda x: 0.45 * np.exp(-x / 2.2) + 0.08 + 0.0022 * max(0, x - 5) ** 2, x_range=[0.3, 10], color=NARANJA, stroke_width=5)
        ley = VGroup(T("loss de train", 22, color=AZUL), T("loss de validación", 22, color=NARANJA)).arrange(DOWN, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.3).shift(UP * 1)
        xl = T("épocas →", 22, color=GRIS).next_to(ax, DOWN, buff=0.1)
        tg = T("Título, ejes y leyenda: los tres los pide la práctica", 22, color=GRIS).next_to(ax, UP, buff=0.2)
        with self.voz("Al acabar, se dibujan las gráficas con lo que hemos ido apuntando en cada época. La práctica pide dos: una de pérdida y otra de accuracy, con título, nombre de los ejes y leyenda."):
            self.play(Create(ax), FadeIn(xl), FadeIn(tg))
            self.play(Create(trc), Create(vac), FadeIn(ley), run_time=3)
        dl = DashedLine(ax.c2p(5, 0), ax.c2p(5, 0.6), color=ROJO)
        dlt = T("aquí empieza\nel overfitting", 20, color=ROJO).next_to(dl, RIGHT, buff=0.1).shift(UP * 0.8)
        with self.voz("Cómo se leen. Si las dos bajan juntas: buen ajuste. Si las dos se quedan altas: underfitting, no aprende. Y si la de entrenamiento sigue bajando pero la de validación sube: overfitting, está memorizando. Aquí pasa a partir de la época cinco."):
            self.play(Create(dl), FadeIn(dlt))
        self.limpiar()
        tt = VGroup(T("Examen final (test)", 32, color=ROJO, weight=BOLD),
                    T("Accuracy ≈ 98%", 28),
                    T("Precision, recall y F1 con promedio «macro»:", 26),
                    T("se calcula para cada dígito y se hace la media", 26, color=GRIS),
                    T("+ matriz de confusión y 10 errores para analizar", 26)).arrange(DOWN, buff=0.3).shift(UP * 0.5)
        with self.voz("Luego, el examen final con el test, también con eval y no grad. Una red así suele sacar alrededor del noventa y ocho por ciento de aciertos."):
            self.play(FadeIn(tt[0]), FadeIn(tt[1]))
        with self.voz("Como hay diez clases, precision, recall y F1 se calculan para cada dígito y se hace la media. A esa media igualitaria se le llama promedio macro. Y se añade la matriz de confusión y unos cuantos errores, para ver qué números confunde."):
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in tt[2:]], lag_ratio=0.4), run_time=2)
        self.limpiar()

        # guardar
        juego = VGroup(E("🎮", 90), T("Guardar partida", 26, color=VERDE)).arrange(DOWN, buff=0.2).shift(LEFT * 4.3 + UP * 0.8)
        fsd = self.ficha("state_dict", "Un diccionario con todos los pesos aprendidos: el nombre de cada capa y sus números. Es tu partida guardada.", "💾", VERDE).scale(0.8).shift(RIGHT * 1.7 + UP * 0.8)
        with self.voz("Entrenar cuesta mucho, así que hay que guardar el resultado. Es como guardar la partida de un videojuego. En PyTorch se guarda el state dict: un diccionario con todos los pesos aprendidos, capa por capa."):
            self.play(FadeIn(juego), FadeIn(fsd, shift=LEFT))
        lineas = [
            "torch.save(model.state_dict(), 'modelo.pt')      # guardar",
            "",
            "model2 = Red()                                    # 1. el plano",
            "model2.load_state_dict(torch.load('modelo.pt'))  # 2. los pesos",
            "model2.eval()                                     # 3. a usarlo",
        ]
        c = codigo(lineas, 19).shift(DOWN * 1.55)
        with self.voz("Se guarda con torch punto save. Y para cargarlo: primero construyes otra vez la red con el plano, la clase Red, vacía. Y luego le cargas los pesos guardados. El state dict son los números, no el plano: por eso necesitas la clase."):
            self.play(FadeIn(c[0]), FadeIn(c[1][0]))
            self.play(FadeIn(c[1][2]))
            self.play(FadeIn(c[1][3]), FadeIn(c[1][4]))
        self.limpiar()

        # inferencia
        self.decir("Y por fin, para qué sirve todo esto: la inferencia, que significa usar la red ya entrenada con fotos nuevas.")
        foto = VGroup(Square(1.4, stroke_color=GRIS, fill_color=BLACK, fill_opacity=1), T("7", 70)).shift(LEFT * 5.4 + UP * 0.6)
        flecha1 = Arrow(foto.get_right(), foto.get_right() + RIGHT * 1.1, buff=0.1, color=GRIS)
        tm = T("model(x)", 22, color=AZUL).next_to(flecha1, UP, buff=0.05)
        logs2 = VGroup(*[VGroup(Rectangle(width=0.62, height=0.5, stroke_color=GRIS, fill_color="#1e293b", fill_opacity=1), T(v, 16)) for v in logs]).arrange(RIGHT, buff=0.04)
        logs2.next_to(flecha1, RIGHT, buff=0.15)
        for cc in logs2:
            cc[1].move_to(cc[0])
        with self.voz("Le damos una foto nueva. La red, en modo eval y sin libreta, saca sus diez logits."):
            self.play(FadeIn(foto))
            self.play(GrowArrow(flecha1), FadeIn(tm), FadeIn(logs2))
        probs = [0.01, 0.0, 0.02, 0.03, 0.0, 0.01, 0.0, 0.89, 0.02, 0.04]
        barras = VGroup(*[Rectangle(width=0.5, height=max(0.03, p * 2.6), fill_color=VERDE if i == 7 else AZUL, fill_opacity=0.9, stroke_width=0)
                          for i, p in enumerate(probs)]).arrange(RIGHT, buff=0.12, aligned_edge=DOWN).shift(RIGHT * 1.2 + DOWN * 1.9)
        etq = VGroup(*[T(str(i), 18, color=GRIS).next_to(b, DOWN, buff=0.08) for i, b in enumerate(barras)])
        tsm = T("softmax → porcentajes", 22, color=MORADO).next_to(barras, LEFT, buff=0.4)
        pc = T("89%", 22, color=VERDE).next_to(barras[7], UP, buff=0.08)
        with self.voz("Ahora sí podemos usar softmax, para convertir los logits en porcentajes que entendamos. El siete se lleva el ochenta y nueve por ciento."):
            self.play(Write(tsm), LaggedStart(*[GrowFromEdge(b, DOWN) for b in barras], lag_ratio=0.05), FadeIn(etq), run_time=2)
            self.play(FadeIn(pc))
        res = T("argmax → «7»", 32, color=VERDE, weight=BOLD).next_to(barras, RIGHT, buff=0.5)
        with self.voz("Y argmax elige la posición del número más alto. La posición siete. La red dice: es un siete, con un ochenta y nueve por ciento de seguridad."):
            self.play(Indicate(barras[7], color=VERDE), Write(res))
        self.limpiar()

        # ---------------- 9. KERAS VS PYTORCH ----------------
        self.seccion(9, "PyTorch contra Keras (y JAX)")
        filas_t = [("Keras", "PyTorch"),
                   ("Sequential([...])", "class Red(nn.Module)"),
                   ("compile()", "criterio + optimizer"),
                   ("fit()", "el bucle for, escrito a mano"),
                   ("evaluate()", "eval() + no_grad() + bucle"),
                   ("predict()", "model(x) + argmax"),
                   ("model.save()", "torch.save(state_dict)")]
        tabla = VGroup()
        for i, (a, b) in enumerate(filas_t):
            fa_ = Text(a, font=MONO, font_size=24, color=VERDE if i else VERDE) if i else T(a, 30, color=VERDE, weight=BOLD)
            fb_ = Text(b, font=MONO, font_size=24, color=NARANJA) if i else T(b, 30, color=NARANJA, weight=BOLD)
            fa_.move_to(LEFT * 3.4 + DOWN * i * 0.6)
            fb_.move_to(RIGHT * 2.4 + DOWN * i * 0.6)
            tabla.add(VGroup(fa_, fb_))
        tabla.move_to(UP * 0.5)
        linea_t = Line(LEFT * 6 + UP * 2.65, RIGHT * 6 + UP * 2.65, color=GRIS).move_to(tabla[0].get_bottom() + DOWN * 0.12)
        with self.voz("La práctica pide comparar con Keras. Cada cosa de Keras tiene su pareja en PyTorch. El modelo: Sequential contra una clase con nn Module. Compile: elegir la pérdida y el optimizador."):
            self.play(FadeIn(tabla[0]), Create(linea_t))
            self.play(FadeIn(tabla[1]))
            self.play(FadeIn(tabla[2]))
        with self.voz("Fit es nuestro bucle escrito a mano. Evaluate es el bucle con eval y no grad. Predict, pasar la foto y hacer argmax. Y guardar, con el state dict."):
            self.play(FadeIn(tabla[3]), Indicate(tabla[3][1], color=AMARILLO))
            self.play(FadeIn(tabla[4]))
            self.play(FadeIn(tabla[5]))
            self.play(FadeIn(tabla[6]))
        self.limpiar()
        comp = VGroup(
            VGroup(T("Keras", 34, color=VERDE, weight=BOLD), T("✔ más rápido de escribir", 24), T("✔ ideal para empezar", 24), T("✘ menos control", 24, color=GRIS)).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
            VGroup(T("PyTorch", 34, color=NARANJA, weight=BOLD), T("✔ control total del bucle", 24), T("✔ favorito en investigación", 24), T("✘ más código", 24, color=GRIS)).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
        ).arrange(RIGHT, buff=2).shift(UP * 0.6)
        with self.voz("Resumiendo. Keras se escribe más rápido y es ideal para empezar. PyTorch da más control: puedes cambiar cualquier paso del bucle, y por eso lo usan tanto en investigación. Con la misma red, los resultados son parecidos."):
            self.play(FadeIn(comp[0], shift=RIGHT * 0.2))
            self.play(FadeIn(comp[1], shift=LEFT * 0.2))
        self.limpiar()
        fj = self.ficha("JAX (ampliación opcional)", "De Google. Es como NumPy con superpoderes: calcula gradientes solo (jax.grad) y acelera las funciones (jax.jit).", "⚡", AMARILLO)
        with self.voz("Y JAX, en una frase: es una librería de Google que es como NumPy con superpoderes. Calcula los gradientes sola, con jax grad, y hace las funciones mucho más rápidas, con jax jit. Es opcional en la práctica."):
            self.play(FadeIn(fj, shift=UP))
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "PyTorch: tú escribes el bucle que Keras esconde en fit()",
            "Tensor = caja de números que puede ir a la GPU y apunta sus cuentas",
            "device = 'cuda' o 'cpu'; modelo y datos, en el mismo sitio (.to)",
            "Dataset = el libro; DataLoader = reparte en lotes y baraja",
            "Modelo = clase que hereda de nn.Module: __init__ + forward",
            "nn.Linear = Dense; la salida son logits (sin softmax)",
            "CrossEntropyLoss + Adam(model.parameters(), lr=0.001)",
            "Bucle: zero_grad → forward → loss → backward → step",
            "Validar: model.eval() + torch.no_grad(); el test, solo al final",
            "Guardar: torch.save(state_dict); predecir: softmax + argmax",
        ])
        with self.voz("Resumen. PyTorch te hace escribir el bucle que Keras esconde. Los datos son tensores, que pueden ir a la GPU, siempre en el mismo sitio que el modelo."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:3]], lag_ratio=0.4))
        with self.voz("El Dataset es el libro y el DataLoader lo reparte en lotes barajados. El modelo es una clase con init y forward, y su salida son logits."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[3:6]], lag_ratio=0.4))
        with self.voz("Se entrena con entropía cruzada y Adam, repitiendo la receta: borrar, adivinar, medir, culpar y corregir."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[6:8]], lag_ratio=0.4))
        with self.voz("Se valida en modo eval y sin gradientes, se guarda el state dict, y se predice con argmax."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[8:]], lag_ratio=0.4))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("🔥", 120), T("¡Ya sabes entrenar una red a mano!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Ahora ya sabes lo que pasa dentro de fit, y puedes hacer la práctica de PyTorch. Si algo no ha quedado claro, vuelve a esa parte. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
