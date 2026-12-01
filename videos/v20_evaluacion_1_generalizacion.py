from base import *


# ---------------- helpers propios de este vídeo ----------------
def codigo(lineas, size=24):
    filas = VGroup(*[Text(l if l else " ", font=MONO, font_size=size, color="#e2e8f0") for l in lineas])
    filas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    caja = RoundedRectangle(corner_radius=0.2, width=filas.width + 0.6, height=filas.height + 0.5,
                            fill_color="#020617", fill_opacity=1, stroke_color=GRIS, stroke_width=1.5).move_to(filas)
    return VGroup(caja, filas)


def marca(fila, color=AMARILLO):
    return SurroundingRectangle(fila, color=color, buff=0.08, stroke_width=3)


def ajusta(m, ancho=12.8):
    if m.width > ancho:
        m.scale_to_fit_width(ancho)
    return m


def caja(texto, color=AZUL, w=2.3, h=1.0, size=24, emoji=None):
    r = RoundedRectangle(corner_radius=0.15, width=w, height=h, stroke_color=color, fill_color=color, fill_opacity=0.22)
    t = T(texto, size)
    if emoji:
        t = VGroup(E(emoji, size + 14), t).arrange(DOWN, buff=0.1)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    if t.height > h - 0.1:
        t.scale_to_fit_height(h - 0.1)
    t.move_to(r)
    return VGroup(r, t)


def cruz(p, s=0.065, color=VERDE):
    return VGroup(Line(p + UL * s, p + DR * s, color=color, stroke_width=3),
                  Line(p + UR * s, p + DL * s, color=color, stroke_width=3))


def bola(p, color=AMARILLO, r=0.065):
    return Circle(radius=r, color=color, stroke_width=3).move_to(p)


def frontera(x):
    return 0.5 + 0.24 * np.sin(5.5 * x + 0.3)


# puntos del dibujo de underfitting / overfitting (fijos para que salgan siempre igual)
_rng = np.random.default_rng(7)
_cand = _rng.uniform(0.06, 0.94, (80, 2))
PUNTOS = [(x, y, "O" if y > frontera(x) else "X") for x, y in _cand if abs(y - frontera(x)) > 0.09][:30]
RUIDO = [(0.22, frontera(0.22) - 0.10, "O"), (0.56, frontera(0.56) + 0.11, "X"), (0.84, frontera(0.84) - 0.10, "O")]


def sobreajuste(x):
    v = frontera(x) + 0.035 * np.sin(38 * x)
    for xi, yi, c in RUIDO:
        g = np.exp(-((x - xi) / 0.035) ** 2)
        v += (-(frontera(xi) - yi + 0.07) if c == "O" else (yi - frontera(xi) + 0.07)) * g
    return float(np.clip(v, 0.02, 0.98))


def panel(funcion, titulo, color):
    ax = Axes(x_range=[0, 1, 1], y_range=[0, 1, 1], x_length=3.6, y_length=2.8, tips=False,
              axis_config={"color": GRIS, "include_ticks": False})
    pts = VGroup()
    for x, y, c in PUNTOS + RUIDO:
        p = ax.c2p(x, y)
        pts.add(bola(p) if c == "O" else cruz(p))
    curva = ax.plot(funcion, x_range=[0, 1, 0.002], color=color, stroke_width=4)
    tit = T(titulo, 28, color=color, weight=BOLD).next_to(ax, UP, buff=0.2)
    return VGroup(ax, pts, curva, tit)


class Video(Clase):
    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("RA2 · Desarrollo de aplicaciones de IA  ·  Vídeo de repaso",
                     "Evaluación de modelos (1): generalizar, validar y elegir", "🎯")
        self.decir("Hola Pau. Este vídeo explica la primera parte del PowerPoint del profe: evaluación, generalización y selección de modelos.")
        self.decir("La pregunta de todo el tema es muy sencilla: ¿cómo sé si mi modelo es bueno de verdad, y cómo elijo el mejor? Vamos a contarlo con palabras fáciles y con los datos de tus prácticas.")
        self.limpiar()

        objetivos = self.lista([
            ("🌍", "1. Generalización: funcionar con datos nuevos"),
            ("✂️", "2. Train, validation y test"),
            ("🎢", "3. Underfitting y overfitting"),
            ("📏", "4. Métricas adecuadas (en el otro vídeo)"),
            ("🔁", "5. Validación cruzada e hiperparámetros"),
            ("⚖️", "6. Comparar y seleccionar"),
        ], size=28, buff=0.3)
        tobj = T("Objetivos de la presentación", 36, color=AMARILLO, weight=BOLD).to_edge(UP, buff=0.4)
        objetivos.next_to(tobj, DOWN, buff=0.4)
        with self.voz("El profe empieza con seis objetivos. Entender qué es generalizar. Distinguir los tres conjuntos de datos: train, validation y test. Y detectar si un modelo es demasiado simple o demasiado complicado."):
            self.play(Write(tobj))
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in objetivos[:3]], lag_ratio=0.4), run_time=2.5)
        with self.voz("Después: elegir métricas, usar validación cruzada y búsqueda de hiperparámetros, y comparar modelos de forma justa para quedarte con el mejor."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in objetivos[3:]], lag_ratio=0.4), run_time=2.5)
        with self.voz("Las métricas, como la matriz de confusión, la precision o el MAE, tienen su propio vídeo. Aquí solo las nombraremos. Hoy toca todo lo demás."):
            self.play(Indicate(objetivos[3], color=GRIS), objetivos[3].animate.set_opacity(0.4))
        self.limpiar()

        mapa = VGroup(
            self.lista([("🛤️", "1. Del entrenamiento a la selección"), ("✂️", "2. Train, validation y test"),
                        ("🚰", "3. Separar antes de aprender: data leakage"), ("🎢", "4. Generalizar: under y overfitting"),
                        ("🎯", "5. Sesgo y varianza"), ("📖", "6. Lo que cuentan train y validation")], size=22, buff=0.3),
            self.lista([("🔁", "7. Validación cruzada"), ("📏", "8. El baseline"),
                        ("🎛️", "9. Parámetros e hiperparámetros"), ("🔍", "10. Grid Search, Random y Pipeline"),
                        ("⚖️", "11. Comparar y elegir"), ("🔒", "12. El test, al final")], size=22, buff=0.3),
        ).arrange(RIGHT, buff=0.8, aligned_edge=UP).move_to(UP * 0.5)
        ajusta(mapa, 12.8)
        with self.voz("Este es el plan: doce pasos. Parecen muchos, pero todos cuentan la misma historia: no engañarnos a nosotros mismos cuando medimos un modelo."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in [*mapa[0], *mapa[1]]], lag_ratio=0.12), run_time=4)
        self.limpiar()

        # ---------------- 1. CAMINO ----------------
        self.seccion(1, "Del entrenamiento a la selección")
        f1 = self.ficha("Modelo", "El programa que aprende de ejemplos y luego da respuestas (predicciones) sobre casos nuevos.", "🤖", MORADO).shift(UP * 1.4)
        f2 = self.ficha("Evaluar", "Ponerle nota al modelo: medir si acierta, y sobre todo si acertará con datos que nunca ha visto.", "📝", AZUL).shift(DOWN * 1.3)
        with self.voz("Primero, dos palabras. Modelo: el programa que aprende a partir de ejemplos y luego responde con casos nuevos. Por ejemplo, decir si un correo es fraudulento."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y evaluar es ponerle nota. Pero no cualquier nota: lo que queremos saber es si acertará con correos que no ha visto nunca."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        pasos = [("Datos", "🗂️"), ("Separación", "✂️"), ("Entrenamiento", "🏋️"), ("Validación\ny ajuste", "🔧"), ("Modelo\nseleccionado", "🏆")]
        cajas = VGroup(*[caja(t, [AZUL, AZUL, NARANJA, MORADO, VERDE][i], w=2.15, h=1.6, size=22, emoji=e) for i, (t, e) in enumerate(pasos)])
        cajas.arrange(RIGHT, buff=0.42).shift(UP * 0.8)
        flechas = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.04, stroke_width=4, max_tip_length_to_length_ratio=0.4) for a, b in zip(cajas[:-1], cajas[1:])])
        with self.voz("Este es el camino completo que dibuja el profe. Empiezas con los datos. Los separas en trozos. Entrenas el modelo con uno de ellos. Lo validas y lo ajustas. Y al final te quedas con el modelo seleccionado."):
            for i, c in enumerate(cajas):
                self.play(FadeIn(c, shift=RIGHT * 0.3), *([GrowArrow(flechas[i - 1])] if i else []), run_time=0.8)
        test = VGroup(E("🔒", 60), T("Test: guardado bajo llave\nhasta el final", 26, color=ROJO)).arrange(RIGHT, buff=0.3).shift(DOWN * 1.5)
        with self.voz("¿Y el test? El test es un trozo de datos que se guarda bajo llave y solo se usa al final del todo, para ver la nota de verdad. Si lo usas antes, ya no sirve como referencia. Esta idea va a salir todo el rato."):
            self.play(FadeIn(test, shift=UP))
            self.play(Indicate(test[0], scale_factor=1.3))
        self.limpiar()

        # ---------------- 2. TRAIN / VALIDATION / TEST ----------------
        self.seccion(2, "Train, validation y test")
        alumno = E("🧑‍🎓", 100).shift(LEFT * 5 + UP * 0.6)
        tres = VGroup(
            VGroup(E("📚", 70), T("Ejercicios de clase", 26), T("TRAIN", 30, color=AZUL, weight=BOLD)).arrange(DOWN, buff=0.15),
            VGroup(E("📝", 70), T("Simulacro de examen", 26), T("VALIDATION", 30, color=NARANJA, weight=BOLD)).arrange(DOWN, buff=0.15),
            VGroup(E("🎓", 70), T("Examen final", 26), T("TEST", 30, color=VERDE, weight=BOLD)).arrange(DOWN, buff=0.15),
        ).arrange(RIGHT, buff=0.9).shift(RIGHT * 1 + UP * 0.6)
        with self.voz("Piensa en cómo te preparas tú para un examen. Primero haces los ejercicios de clase: con ellos aprendes. Eso es el train, el conjunto de entrenamiento."):
            self.play(FadeIn(alumno), FadeIn(tres[0], shift=UP))
        with self.voz("Luego haces un simulacro, un examen de prueba, para ver cómo vas y decidir qué cambias: si estudias de otra forma, si repasas más un tema. Eso es la validation."):
            self.play(FadeIn(tres[1], shift=UP))
        with self.voz("Y al final, el examen de verdad, con preguntas que no has visto nunca. Eso es el test. Solo se hace una vez, al final."):
            self.play(FadeIn(tres[2], shift=UP))
        self.limpiar()

        ft = self.ficha("Train (entrenamiento)", "Los datos con los que el modelo APRENDE sus números internos.", "📚", AZUL).scale(0.72).shift(UP * 1.8)
        fv = self.ficha("Validation (validación)", "Datos para COMPARAR configuraciones y tomar decisiones. No se usan para aprender.", "📝", NARANJA).scale(0.72).shift(DOWN * 0.05)
        fs = self.ficha("Test (prueba final)", "Datos guardados para la nota FINAL. Solo se miran una vez, al final.", "🎓", VERDE).scale(0.72).shift(DOWN * 1.8)
        with self.voz("Dicho como en las diapositivas. Train: los datos con los que el modelo aprende sus números internos, que se llaman parámetros."):
            self.play(FadeIn(ft, shift=UP))
        with self.voz("Validation: los datos para comparar configuraciones y tomar decisiones mientras desarrollas. Ojo: no entran en el entrenamiento."):
            self.play(FadeIn(fv, shift=UP))
        with self.voz("Y test: los datos reservados para estimar el rendimiento final, con casos que no se han usado para nada. Solo se usa al final."):
            self.play(FadeIn(fs, shift=UP))
        self.limpiar()

        barra = Rectangle(width=11, height=0.9, fill_color=GRIS, fill_opacity=0.5, stroke_color=WHITE).shift(UP * 1.4)
        tb = T("1.000 correos", 30).next_to(barra, UP, buff=0.25)
        with self.voz("Vamos con números. Imagina que tienes mil correos para tu detector de fraude."):
            self.play(FadeIn(barra), Write(tb))
        partes = VGroup(
            Rectangle(width=11 * 0.70, height=0.9, fill_color=AZUL, fill_opacity=0.85, stroke_color=WHITE),
            Rectangle(width=11 * 0.15, height=0.9, fill_color=NARANJA, fill_opacity=0.85, stroke_color=WHITE),
            Rectangle(width=11 * 0.15, height=0.9, fill_color=VERDE, fill_opacity=0.85, stroke_color=WHITE),
        ).arrange(RIGHT, buff=0).move_to(barra)
        nombres = VGroup(T("70 % train", 26, color=AZUL), T("15 % val.", 22, color=NARANJA), T("15 % test", 22, color=VERDE))
        cifras = VGroup(T("700", 30, weight=BOLD), T("150", 26, weight=BOLD), T("150", 26, weight=BOLD))
        for n, c, p in zip(nombres, cifras, partes):
            n.next_to(p, DOWN, buff=0.25)
            c.move_to(p)
        with self.voz("Un reparto típico es setenta, quince, quince. Setecientos correos para entrenar, ciento cincuenta para validar y ciento cincuenta para el test."):
            self.play(ReplacementTransform(barra, partes), run_time=1.5)
            self.play(LaggedStart(*[FadeIn(VGroup(n, c)) for n, c in zip(nombres, cifras)], lag_ratio=0.4))
        nota = T("Es orientativo: depende del tamaño del dataset", 26, color=GRIS).shift(DOWN * 1.2)
        with self.voz("Esto es solo un ejemplo orientativo. Si tienes millones de datos, con un uno por ciento de test ya te sobra. Si tienes pocos, hay que repartir con más cuidado."):
            self.play(FadeIn(nota))
        self.limpiar()

        # slide 5: modelo A vs B
        self.decir("Ahora una idea clave de la diapositiva cinco: un buen resultado en entrenamiento no es suficiente.")
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 100, 25], x_length=8, y_length=3.6, tips=False,
                  axis_config={"color": GRIS, "include_ticks": False}).shift(DOWN * 0.3)
        def barra_v(xc, val, color):
            return Rectangle(width=0.8, height=3.6 * val / 100, fill_color=color, fill_opacity=0.85, stroke_width=0).move_to(ax.c2p(xc, 0), aligned_edge=DOWN)
        ba = VGroup(barra_v(0.6, 99, AZUL), barra_v(1.4, 55, NARANJA))
        bb = VGroup(barra_v(2.6, 88, AZUL), barra_v(3.4, 85, NARANJA))
        va = VGroup(*[T(v, 24).next_to(b, UP, buff=0.1) for v, b in zip(["excelente", "pobre"], ba)])
        vb = VGroup(*[T(v, 24).next_to(b, UP, buff=0.1) for v, b in zip(["bueno", "bueno"], bb)])
        na = VGroup(E("🦜", 50), T("Modelo A", 28, color=ROJO)).arrange(RIGHT).next_to(ax.c2p(1, 0), DOWN, buff=0.25)
        nb = VGroup(E("🦉", 50), T("Modelo B", 28, color=VERDE)).arrange(RIGHT).next_to(ax.c2p(3, 0), DOWN, buff=0.25)
        ley = VGroup(VGroup(Square(0.25, fill_color=AZUL, fill_opacity=1, stroke_width=0), T("train", 22)).arrange(RIGHT),
                     VGroup(Square(0.25, fill_color=NARANJA, fill_opacity=1, stroke_width=0), T("datos nuevos", 22)).arrange(RIGHT)).arrange(DOWN, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.3)
        self.play(Create(ax), FadeIn(ley))
        with self.voz("El modelo A es como un loro: en los datos de entrenamiento lo hace genial, casi perfecto. Pero con datos nuevos, se hunde. Se ha aprendido las respuestas de memoria."):
            self.play(GrowFromEdge(ba[0], DOWN), FadeIn(va[0]), FadeIn(na))
            self.play(GrowFromEdge(ba[1], DOWN), FadeIn(va[1]))
        with self.voz("El modelo B es como un búho listo: en train saca un poco menos, pero con datos nuevos lo hace igual de bien. Ha entendido el patrón."):
            self.play(GrowFromEdge(bb[0], DOWN), FadeIn(vb[0]), FadeIn(nb))
            self.play(GrowFromEdge(bb[1], DOWN), FadeIn(vb[1]))
        frase = T("Objetivo: aprender patrones que funcionen con datos NUEVOS", 28, color=AMARILLO).to_edge(UP, buff=0.9)
        ajusta(frase)
        with self.voz("Nos quedamos con el B. Porque el objetivo del machine learning no es memorizar los datos de entrenamiento, sino aprender patrones que funcionen con datos nuevos."):
            self.play(Circumscribe(VGroup(bb, nb), color=VERDE), Write(frase))
        self.limpiar()

        # ---------------- 3. SEPARAR ANTES / LEAKAGE ----------------
        self.seccion(3, "Separar antes de aprender: data leakage")
        fp = self.ficha("Preprocesar y escalar", "Preparar los datos antes de entrenar. Escalar = poner todas las columnas en una medida parecida.", "🧽", AZUL).shift(UP * 1.4)
        fsc = self.ficha("Scaler", "La herramienta que escala. Para hacerlo, primero APRENDE de los datos: su media, su mínimo, su máximo.", "📐", MORADO).shift(DOWN * 1.3)
        with self.voz("Antes de entrenar, casi siempre preparamos los datos. Eso se llama preprocesar. Un ejemplo típico es escalar: poner todas las columnas en una medida parecida, como pasar euros y céntimos a la misma moneda."):
            self.play(FadeIn(fp, shift=UP))
        with self.voz("La herramienta que lo hace se llama scaler. Y aquí está el truco: el scaler, para escalar, primero aprende cosas de los datos, como la media, el mínimo o el máximo."):
            self.play(FadeIn(fsc, shift=UP))
        self.limpiar()

        pasos = [("Dataset\ncompleto", AZUL), ("1. Separar\ntrain / test", AMARILLO), ("2. fit\nsolo con train", NARANJA),
                 ("3. Transformar\ntrain", AZUL), ("4. Transformar\ntest", VERDE)]
        cj = VGroup(*[caja(t, c, w=2.25, h=1.15, size=22) for t, c in pasos]).arrange(RIGHT, buff=0.35).shift(UP * 1.9)
        fl = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.03, stroke_width=4, max_tip_length_to_length_ratio=0.4) for a, b in zip(cj[:-1], cj[1:])])
        with self.voz("El orden correcto es este. Primero separas el dataset en train y test. Después, el scaler aprende solo con el train: eso es hacer fit. Y luego aplicas esa misma transformación al train y al test."):
            for i, c in enumerate(cj):
                self.play(FadeIn(c, shift=RIGHT * 0.2), *([GrowArrow(fl[i - 1])] if i else []), run_time=0.7)
        cod = codigo(["scaler.fit(X_train)", "X_train_scaled = scaler.transform(X_train)", "X_test_scaled  = scaler.transform(X_test)"], 24).shift(DOWN * 0.6)
        self.play(FadeIn(cod))
        expl = [(0, "En código: scaler punto fit de X train. Fit significa ajustar o aprender. Aquí el scaler mira solo el train y aprende, por ejemplo, su media."),
                (1, "Transform significa transformar: aplicar lo aprendido. Primero al train."),
                (2, "Y después al test, pero con la media que salió del train. El test nunca enseña nada. Solo recibe la misma transformación.")]
        m = None
        for i, texto in expl:
            nm = marca(cod[1][i])
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()

        # ejemplo numérico de la media contaminada
        tr = VGroup(*[T(v, 30, color=AZUL) for v in ["10", "20", "30"]]).arrange(RIGHT, buff=0.5)
        ts = VGroup(*[T(v, 30, color=VERDE) for v in ["90"]])
        grupo = VGroup(VGroup(T("train", 24, color=AZUL), tr).arrange(DOWN), VGroup(T("test", 24, color=VERDE), ts).arrange(DOWN)).arrange(RIGHT, buff=1.5).shift(UP * 1.6)
        bien = T("Media aprendida del train = (10+20+30) ÷ 3 = 20", 28, color=VERDE).shift(UP * 0.1)
        mal = T("Si escalas ANTES de separar: (10+20+30+90) ÷ 4 = 37,5", 28, color=ROJO).shift(DOWN * 0.8)
        with self.voz("Mira por qué importa. El train tiene diez, veinte y treinta. El test tiene un noventa. Si el scaler aprende solo del train, la media es veinte. Correcto."):
            self.play(FadeIn(grupo))
            self.play(Write(bien))
        with self.voz("Pero si escalas antes de separar, la media sale treinta y siete y medio. ¡Ese noventa del test se ha colado en lo que aprende el modelo! Es como si en los ejercicios de clase se hubiera filtrado una pregunta del examen."):
            self.play(Write(mal))
            self.play(Indicate(ts, color=ROJO, scale_factor=1.5))
        self.limpiar()

        fl_ = self.ficha("Data leakage (fuga de datos)", "Cuando al modelo le llega, mientras aprende, información que en la vida real NO tendría al predecir.", "🚰", ROJO)
        with self.voz("A esto se le llama data leakage, que significa fuga de datos. Pasa cuando al modelo le llega, mientras aprende, información que en la vida real no tendría en el momento de predecir. Es como copiar en un examen con las respuestas filtradas."):
            self.play(FadeIn(fl_, shift=UP))
        self.limpiar()
        casos = VGroup(
            caja("Escalar antes\ndel split", ROJO, w=3.8, h=1.9, size=26, emoji="📐"),
            caja("Elegir variables\ncon todo el dataset", ROJO, w=3.8, h=1.9, size=26, emoji="🧺"),
            caja("Usar una variable\ndel futuro", ROJO, w=3.8, h=1.9, size=26, emoji="🔮"),
        ).arrange(RIGHT, buff=0.4).shift(UP * 1.5)
        tl = T("Los 3 casos de data leakage", 32, color=AMARILLO, weight=BOLD).next_to(casos, UP, buff=0.3)
        self.play(Write(tl))
        expl = VGroup(
            T("La media, el mínimo y el máximo\nquedan contaminados por el test.", 22),
            T("El test ayuda a escoger columnas:\nparecen mejores de lo que son.", 22),
            T("«¿El usuario lo marcó como fraude?»\nEso solo se sabe DESPUÉS.", 22),
        )
        for e, c in zip(expl, casos):
            e.next_to(c, DOWN, buff=0.3)
            ajusta(e, 4.1)
        with self.voz("El profe da tres casos. Uno: escalar antes de separar, lo que acabamos de ver. El scaler aprende también del test y sus números quedan contaminados."):
            self.play(FadeIn(casos[0], shift=UP), FadeIn(expl[0]))
        with self.voz("Dos: elegir qué columnas usa el modelo mirando todo el dataset, test incluido. Las columnas elegidas parecerán más útiles de lo que son con datos nuevos."):
            self.play(FadeIn(casos[1], shift=UP), FadeIn(expl[1]))
        with self.voz("Tres: usar una variable del futuro. Por ejemplo, para detectar un correo fraudulento, usar la columna: el usuario lo denunció como fraude. Eso solo se sabe después. En la vida real, en el momento de predecir, no existe."):
            self.play(FadeIn(casos[2], shift=UP), FadeIn(expl[2]))
        aviso = VGroup(E("⚠️", 45), T("Métricas excelentes en desarrollo... y fallo en producción", 26, color=AMARILLO)).arrange(RIGHT).shift(DOWN * 1.9)
        ajusta(aviso)
        fprod = self.ficha("Producción", "Cuando el modelo ya se usa de verdad, con datos reales y nuevos.", "🏭", NARANJA).scale(0.6).to_edge(DOWN, buff=1.0)
        with self.voz("El peligro del leakage es que da notas excelentes pero falsas. El modelo parece buenísimo mientras lo desarrollas y luego falla en producción."):
            self.play(FadeIn(aviso))
        self.play(FadeOut(aviso))
        with self.voz("Producción significa cuando el modelo ya se usa de verdad, en el mundo real, con datos nuevos."):
            self.play(FadeIn(fprod, shift=UP))
        self.limpiar()

        # ---------------- 4. GENERALIZAR ----------------
        self.seccion(4, "Generalizar: underfitting y overfitting")
        fg = self.ficha("Generalización", "Que el modelo siga funcionando bien con datos NUEVOS del mismo problema.", "🌍", VERDE).shift(UP * 1.4)
        fr = self.ficha("Ruido", "Casualidades y errores sueltos en los datos que no forman parte del patrón real. Como manchas en una foto.", "📸", GRIS).shift(DOWN * 1.3)
        with self.voz("Generalización es la capacidad de un modelo de seguir funcionando bien con datos nuevos del mismo problema. Generalizar es pasar de los ejemplos concretos a la regla general."):
            self.play(FadeIn(fg, shift=UP))
        with self.voz("Y ruido son las casualidades y los errores sueltos que tienen los datos, que no forman parte del patrón de verdad. Como las manchas de una foto: no son parte del paisaje."):
            self.play(FadeIn(fr, shift=UP))
        self.limpiar()

        ax = Axes(x_range=[0, 10, 1], y_range=[0, 8, 2], x_length=9, y_length=4.2, tips=False,
                  axis_config={"color": GRIS, "include_ticks": False}).shift(DOWN * 0.15 + LEFT * 0.5)
        xs = [0.5 + i for i in range(10)]
        ruido = [0.6, -0.5, 0.5, -0.7, 0.6, -0.4, 0.7, -0.6, 0.4, -0.5]
        tend = lambda x: 1 + 0.55 * x
        pts = VGroup(*[Dot(ax.c2p(x, tend(x) + r), radius=0.08, color=AZUL) for x, r in zip(xs, ruido)])
        memo = ax.plot(lambda x: tend(x) + sum(r * 1.5 * np.exp(-((x - xi) / 0.45) ** 2) for xi, r in zip(xs, ruido)),
                       x_range=[0.3, 9.7, 0.02], color=ROJO, stroke_width=4)
        patron = ax.plot(tend, x_range=[0.3, 9.7], color=VERDE, stroke_width=5)
        lt = VGroup(T("memoriza (sigue el ruido)", 22, color=ROJO), T("aprende el patrón", 22, color=VERDE)).arrange(DOWN, aligned_edge=LEFT).next_to(ax, UP, buff=0.1).shift(LEFT * 1.5)
        with self.voz("Míralo con puntos. Cada punto es un ejemplo de entrenamiento. Se ve que van subiendo, pero cada uno con su pequeña casualidad."):
            self.play(Create(ax), LaggedStart(*[FadeIn(p, scale=0.5) for p in pts], lag_ratio=0.1))
        with self.voz("Un modelo que memoriza pasa por todos los puntos, haciendo curvas raras para no fallar ninguno. Se aprende hasta el ruido."):
            self.play(Create(memo), FadeIn(lt[0]), run_time=2.5)
        with self.voz("Un modelo que aprende de verdad dibuja la tendencia general y deja pasar las casualidades."):
            self.play(Create(patron), FadeIn(lt[1]), run_time=2)
        xn = 6.65
        nuevo = Star(n=5, outer_radius=0.17, color=AMARILLO, fill_opacity=1).move_to(ax.c2p(xn, tend(xn) - 0.3))
        tn = T("dato nuevo", 22, color=AMARILLO).next_to(nuevo, DR, buff=0.05)
        lin_r = DashedLine(nuevo.get_center(), ax.input_to_graph_point(xn, memo), color=ROJO)
        lin_v = DashedLine(nuevo.get_center(), ax.input_to_graph_point(xn, patron), color=VERDE)
        with self.voz("Ahora llega un dato nuevo, la estrella. La línea verde se equivoca muy poquito. La roja, que había memorizado una casualidad justo ahí, falla mucho más."):
            self.play(FadeIn(nuevo, scale=2), FadeIn(tn))
            self.play(Create(lin_v), Create(lin_r))
        self.decir("Por eso el objetivo real no es sacar la máxima nota en train, sino encontrar un equilibrio que funcione fuera de los datos de entrenamiento.")
        self.limpiar()

        # tres paneles
        self.decir("Ahora el dibujo de la diapositiva nueve. Tenemos dos tipos de puntos: cruces verdes y círculos amarillos. El modelo tiene que dibujar una frontera que los separe.")
        fz = self.ficha("Frontera de decisión", "La línea que dibuja el modelo: a un lado dice «clase A», al otro «clase B».", "🚧", AZUL).scale(0.65).to_edge(DOWN, buff=1.0)
        p1 = panel(lambda x: 0.62 - 0.22 * x, "Underfitting", GRIS)
        p2 = panel(frontera, "Buen ajuste", VERDE)
        p3 = panel(sobreajuste, "Overfitting", ROJO)
        paneles = VGroup(p1, p2, p3).arrange(RIGHT, buff=0.55).shift(UP * 0.55)
        with self.voz("Frontera de decisión: la línea que dibuja el modelo. A un lado dice cruz, al otro dice círculo."):
            self.play(FadeIn(fz, shift=UP))
            self.play(*[FadeIn(VGroup(p[0], p[1])) for p in paneles], run_time=1.5)
        self.play(FadeOut(fz))
        c1 = T("Falla en train\ny en validation", 22, color=GRIS).next_to(p1[0], DOWN, buff=0.25)
        c2 = T("Bien en datos\nnuevos", 22, color=VERDE).next_to(p2[0], DOWN, buff=0.25)
        c3 = T("Train perfecto,\nvalidation peor", 22, color=ROJO).next_to(p3[0], DOWN, buff=0.25)
        with self.voz("Underfitting, que significa quedarse corto. La frontera es una raya recta, demasiado simple. No captura la forma de los datos, así que falla mucho, en train y en validation."):
            self.play(Create(p1[2]), Write(p1[3]), run_time=1.5)
            self.play(FadeIn(c1))
        with self.voz("Buen ajuste. La frontera sigue la forma general de los datos, y deja pasar los tres puntitos raros, que son ruido. Así funcionará bien con datos nuevos."):
            self.play(Create(p2[2]), Write(p2[3]), run_time=2)
            self.play(FadeIn(c2))
        with self.voz("Overfitting, que significa pasarse. La frontera se retuerce para meter cada puntito raro en su lado. En train no falla ni uno, pero ha memorizado el ruido, y con datos nuevos fallará."):
            self.play(Create(p3[2]), Write(p3[3]), run_time=3)
            self.play(FadeIn(c3))
            self.play(*[Indicate(p3[1][len(PUNTOS) + i], color=ROJO, scale_factor=2) for i in range(3)])
        frase = T("Más complejidad NO significa mejor modelo", 28, color=AMARILLO, weight=BOLD).to_edge(UP, buff=0.35)
        with self.voz("La frase del profe: más complejidad no significa automáticamente un modelo mejor."):
            self.play(FadeIn(frase))
        self.limpiar()
        f_u = self.ficha("Underfitting (subajuste)", "Modelo demasiado simple. Como estudiar solo el índice del libro: fallas en clase y en el examen.", "😴", GRIS).scale(0.85).shift(UP * 1.35)
        f_o = self.ficha("Overfitting (sobreajuste)", "Modelo que memoriza. Como aprenderte las respuestas de memoria: en clase perfecto, en el examen fatal.", "🦜", ROJO).scale(0.85).shift(DOWN * 1.3)
        with self.voz("Para recordarlo. Underfitting es como estudiar solo el índice del libro: fallas en los ejercicios y en el examen."):
            self.play(FadeIn(f_u, shift=UP))
        with self.voz("Overfitting es como aprenderte de memoria las soluciones de los ejercicios: en clase, perfecto; en el examen, con preguntas nuevas, fatal."):
            self.play(FadeIn(f_o, shift=UP))
        self.limpiar()

        # ---------------- 5. SESGO-VARIANZA ----------------
        self.seccion(5, "El equilibrio sesgo-varianza")
        f_s = self.ficha("Sesgo (bias)", "Error por ser demasiado SIMPLE. Como el amigo que siempre dice «mañana hará sol»: falla siempre igual.", "☀️", NARANJA).scale(0.85).shift(UP * 1.35)
        f_v = self.ficha("Varianza", "Error por ser demasiado SENSIBLE a los datos de train. Como el amigo que cambia de opinión con cada cosa que oye.", "🌪️", MORADO).scale(0.85).shift(DOWN * 1.3)
        with self.voz("Dos palabras nuevas. Ojo, que sesgo aquí no es el sesgo de la neurona ni el sesgo ético. Aquí, sesgo es el error que comete un modelo por ser demasiado simple. Como el amigo que siempre dice: mañana hará sol. Es terco y falla siempre igual."):
            self.play(FadeIn(f_s, shift=UP))
        with self.voz("Varianza es el error por ser demasiado sensible a los datos de entrenamiento. Como el amigo que cambia de opinión con cada cosa que oye. Si le das otros datos, te da un modelo totalmente distinto."):
            self.play(FadeIn(f_v, shift=UP))
        self.limpiar()
        tri = VGroup(
            VGroup(T("Alto sesgo", 28, color=NARANJA, weight=BOLD), T("→ Underfitting", 28)).arrange(RIGHT, buff=0.2),
            VGroup(T("Alta varianza", 28, color=MORADO, weight=BOLD), T("→ Overfitting", 28)).arrange(RIGHT, buff=0.2),
            VGroup(T("Equilibrio", 28, color=VERDE, weight=BOLD), T("→ Buen modelo", 28)).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).shift(UP * 0.6)
        with self.voz("Así que: alto sesgo es underfitting. Alta varianza es overfitting. Y lo que buscamos es el equilibrio: complejidad suficiente para aprender el patrón, sin memorizar el ruido."):
            self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in tri], lag_ratio=0.6), run_time=3.5)
        self.limpiar()

        ax = Axes(x_range=[0, 10, 1], y_range=[0, 1.1, 0.5], x_length=8.6, y_length=4.2, tips=False,
                  axis_config={"color": GRIS, "include_ticks": False}).shift(DOWN * 0.1 + LEFT * 0.9)
        e_tr = lambda x: 0.85 * np.exp(-x / 2.6) + 0.04
        e_va = lambda x: 0.85 * np.exp(-x / 2.6) + 0.1 + 0.0075 * x ** 2
        xs_ = np.linspace(0, 10, 1001)
        xopt = float(xs_[np.argmin([e_va(x) for x in xs_])])
        ctr = ax.plot(e_tr, color=AZUL, stroke_width=5)
        cva = ax.plot(e_va, color=NARANJA, stroke_width=5)
        xl = T("complejidad del modelo →", 22, color=GRIS).next_to(ax, DOWN, buff=0.1)
        yl = T("error", 22, color=GRIS).rotate(PI / 2).next_to(ax, LEFT, buff=0.1)
        ley = VGroup(T("error en train", 22, color=AZUL), T("error en validation", 22, color=NARANJA)).arrange(DOWN, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.15).shift(UP * 1)
        with self.voz("Y ahora la curva de la diapositiva diez. Abajo, la complejidad del modelo: de izquierda a derecha, modelos cada vez más complicados. Por ejemplo, un árbol de decisión cada vez más profundo."):
            self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        with self.voz("La línea azul es el error en train. Al aumentar la complejidad, baja y baja sin parar: un modelo más complicado siempre se aprende mejor sus ejercicios."):
            self.play(Create(ctr), FadeIn(ley[0]), run_time=2.5)
        with self.voz("La naranja es el error en validation. Al principio también baja. Pero llega un punto en que vuelve a subir: el modelo empieza a memorizar."):
            self.play(Create(cva), FadeIn(ley[1]), run_time=2.5)
        punto = Dot(ax.c2p(0.3, e_va(0.3)), radius=0.12, color=AMARILLO)
        zona_u = T("underfitting", 24, color=GRIS).move_to(ax.c2p(1.6, 1.02))
        zona_o = T("overfitting", 24, color=ROJO).move_to(ax.c2p(8.6, 1.02))
        with self.voz("Vamos a recorrerla. A la izquierda, los dos errores son altos: underfitting. A la derecha, train casi cero pero validation subiendo: overfitting."):
            self.play(FadeIn(punto), FadeIn(zona_u))
            self.play(punto.animate.move_to(ax.c2p(9.5, e_va(9.5))), run_time=2.5)
            self.play(FadeIn(zona_o))
        lo = DashedLine(ax.c2p(xopt, 0), ax.c2p(xopt, 1.0), color=VERDE)
        to = T("punto óptimo", 24, color=VERDE).next_to(ax.c2p(xopt, 0.35), RIGHT, buff=0.1)
        with self.voz("¿Y dónde está el mejor modelo? Justo en el mínimo del error de validation. Ni muy simple, ni muy complicado."):
            self.play(punto.animate.move_to(ax.c2p(xopt, e_va(xopt))), run_time=1.5)
            self.play(Create(lo), Write(to))
            self.play(Flash(punto, color=VERDE))
        self.limpiar()

        # ---------------- 6. TRAIN Y VALIDATION CUENTAN HISTORIAS ----------------
        self.seccion(6, "Lo que cuentan train y validation")
        self.decir("Esto lo hiciste en el ejercicio tres de la práctica: tres modelos para detectar correos fraudulentos. Cada uno con su nota en train y en validation, en porcentaje de aciertos.")
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 100, 25], x_length=8, y_length=3.7, tips=False,
                  axis_config={"color": GRIS, "include_ticks": False}).shift(DOWN * 0.25 + LEFT * 1.6)
        datos = [("A", 99, 72, 1), ("B", 86, 84, 3), ("C", 65, 63, 5)]
        barras, cifras, nombres = VGroup(), VGroup(), VGroup()
        for n, a, b, xc in datos:
            r1 = Rectangle(width=0.75, height=3.7 * a / 100, fill_color=AZUL, fill_opacity=0.85, stroke_width=0).move_to(ax.c2p(xc - 0.4, 0), aligned_edge=DOWN)
            r2 = Rectangle(width=0.75, height=3.7 * b / 100, fill_color=NARANJA, fill_opacity=0.85, stroke_width=0).move_to(ax.c2p(xc + 0.4, 0), aligned_edge=DOWN)
            barras.add(VGroup(r1, r2))
            cifras.add(VGroup(T(f"{a}", 22).next_to(r1, UP, buff=0.08), T(f"{b}", 22).next_to(r2, UP, buff=0.08)))
            nombres.add(T("Modelo " + n, 24).next_to(ax.c2p(xc, 0), DOWN, buff=0.2))
        ley = VGroup(VGroup(Square(0.25, fill_color=AZUL, fill_opacity=1, stroke_width=0), T("train", 22)).arrange(RIGHT),
                     VGroup(Square(0.25, fill_color=NARANJA, fill_opacity=1, stroke_width=0), T("validation", 22)).arrange(RIGHT)).arrange(RIGHT, buff=0.5).next_to(ax, UP, buff=0.2)
        self.play(Create(ax), FadeIn(ley), FadeIn(nombres))
        diag = VGroup(
            T("Train bueno, validation peor\n→ OVERFITTING", 22, color=ROJO),
            T("Los dos buenos y cerca\n→ GENERALIZA", 22, color=VERDE),
            T("Los dos malos\n→ UNDERFITTING", 22, color=GRIS),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55).next_to(ax, RIGHT, buff=0.35)
        with self.voz("Modelo A: noventa y nueve por ciento en train, pero setenta y dos en validation. Veintisiete puntos de diferencia. Train bueno y validation mucho peor: overfitting. Ha memorizado."):
            self.play(*[GrowFromEdge(r, DOWN) for r in barras[0]], FadeIn(cifras[0]))
            self.play(FadeIn(diag[0], shift=LEFT * 0.2))
        with self.voz("Modelo B: ochenta y seis en train y ochenta y cuatro en validation. Los dos buenos y muy cerca. Este generaliza: ha aprendido el patrón."):
            self.play(*[GrowFromEdge(r, DOWN) for r in barras[1]], FadeIn(cifras[1]))
            self.play(FadeIn(diag[1], shift=LEFT * 0.2))
        with self.voz("Modelo C: sesenta y cinco y sesenta y tres. Cerca, sí, pero los dos malos. Es demasiado simple: underfitting."):
            self.play(*[GrowFromEdge(r, DOWN) for r in barras[2]], FadeIn(cifras[2]))
            self.play(FadeIn(diag[2], shift=LEFT * 0.2))
        with self.voz("¿Con cuál te quedas? Con el B, aunque el A tenga mejor nota en train. Lo que importa es validation, y que no haya mucha distancia entre las dos."):
            self.play(Circumscribe(VGroup(barras[1], nombres[1]), color=VERDE), Indicate(diag[1]))
        self.limpiar()
        dl = VGroup(E("🧠", 70), T("En deep learning verás esta misma idea\ncon dos curvas: loss y val_loss", 30)).arrange(RIGHT, buff=0.4)
        with self.voz("Y un adelanto: en deep learning volverás a ver esta idea con dos curvas que se llaman loss y val loss: el error en train y el error en validation. Se leen igual."):
            self.play(FadeIn(dl, shift=UP))
        self.limpiar()

        # ---------------- 7. VALIDACIÓN CRUZADA ----------------
        self.seccion(7, "Validación cruzada")
        self.decir("Un problema: si separas los datos una sola vez, la nota puede depender mucho de la suerte. Quizá te tocaron correos fáciles en validation, o justo los más difíciles.")
        dado = E("🎲", 90).shift(LEFT * 4.5 + UP * 0.4)
        exam = VGroup(*[VGroup(E("📝", 55), T(t, 24)).arrange(DOWN, buff=0.1) for t in ["7,5", "6", "8", "7", "7,5"]]).arrange(RIGHT, buff=0.55).shift(RIGHT * 1 + UP * 0.6)
        media = T("Media: 7,2", 34, color=VERDE, weight=BOLD).shift(DOWN * 1.2 + RIGHT * 1)
        with self.voz("Es como si tu nota del curso dependiera de un solo examen: te puede tocar justo el tema que te sabías, o el que no. Es más justo hacer cinco exámenes de temas distintos y hacer la media."):
            self.play(FadeIn(dado))
            self.play(Rotate(dado, PI), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(e, shift=UP * 0.3) for e in exam], lag_ratio=0.3), run_time=2)
            self.play(Write(media))
        self.limpiar()
        fcv = self.ficha("Validación cruzada (cross-validation)", "Repetir entrenar y validar varias veces, cada vez con un trozo distinto como validación, y hacer la media.", "🔁", AZUL).shift(UP * 1.4)
        ffd = self.ficha("Fold", "Cada uno de los trozos en que partimos los datos. Fold significa «pliegue».", "🧩", NARANJA).shift(DOWN * 1.4)
        with self.voz("Eso es la validación cruzada, en inglés cross validation: repetir el entrenamiento varias veces, usando cada vez un trozo distinto como validación, y hacer la media."):
            self.play(FadeIn(fcv, shift=UP))
        with self.voz("Y cada trozo se llama fold, que en inglés significa pliegue, como cuando doblas un papel en partes."):
            self.play(FadeIn(ffd, shift=UP))
        self.limpiar()

        todo = Rectangle(width=9, height=0.5, fill_color=GRIS, fill_opacity=0.4, stroke_color=WHITE).shift(UP * 3.0 + LEFT * 0.6)
        tt = T("todos los datos", 20).move_to(todo)
        trn = Rectangle(width=7.2, height=0.5, fill_color=VERDE, fill_opacity=0.35, stroke_color=WHITE)
        tst = Rectangle(width=1.8, height=0.5, fill_color=AZUL, fill_opacity=0.35, stroke_color=WHITE)
        sep = VGroup(trn, tst).arrange(RIGHT, buff=0).next_to(todo, DOWN, buff=0.2)
        tsep = VGroup(T("train", 20).move_to(trn), T("test 🔒", 20).move_to(tst))
        with self.voz("Así se hace K-Fold. Primero, como siempre, apartas el test y lo guardas bajo llave."):
            self.play(FadeIn(todo), FadeIn(tt))
            self.play(TransformFromCopy(todo, sep), FadeIn(tsep))
        filas = VGroup()
        for i in range(5):
            fila = VGroup(*[Rectangle(width=1.44, height=0.45, stroke_color=WHITE, stroke_width=1.5,
                                      fill_color=AZUL if j == i else VERDE, fill_opacity=0.8 if j == i else 0.3) for j in range(5)]).arrange(RIGHT, buff=0)
            filas.add(fila)
        filas.arrange(DOWN, buff=0.13).next_to(sep, DOWN, buff=0.35).align_to(trn, LEFT)
        rot = VGroup(*[T(f"Ronda {i + 1}", 20, color=GRIS).next_to(f, LEFT, buff=0.2) for i, f in enumerate(filas)])
        notas = [84, 81, 86, 83, 85]
        tn = VGroup(*[T(f"{n} %", 22, color=AMARILLO).next_to(f, RIGHT, buff=0.3) for n, f in zip(notas, filas)])
        with self.voz("El train lo partes en k trozos iguales. Aquí k vale cinco. En la primera ronda, el fold uno hace de validación, en azul, y el modelo entrena con los otros cuatro, en verde."):
            self.play(FadeIn(filas[0]), FadeIn(rot[0]))
            self.play(FadeIn(tn[0], shift=LEFT * 0.2))
        with self.voz("En la segunda ronda, el que valida es el fold dos. Y así, hasta que cada trozo ha sido validación exactamente una vez. Cinco rondas, cinco notas."):
            for i in range(1, 5):
                self.play(FadeIn(filas[i], shift=DOWN * 0.2), FadeIn(rot[i]), run_time=0.6)
                self.play(FadeIn(tn[i], shift=LEFT * 0.2), run_time=0.4)
        res = T("Resultado: 83,8 % ± 1,7", 30, color=VERDE, weight=BOLD).next_to(filas, DOWN, buff=0.3)
        with self.voz("El resultado se da como la media, ochenta y tres coma ocho por ciento, más o menos lo que varía entre folds, uno coma siete. Si varía poco, el modelo es estable. Mucho más fiable que una sola partición."):
            self.play(Write(res))
            self.play(Indicate(tn))
        self.limpiar()

        kf = VGroup(T("K-Fold", 36, color=AZUL, weight=BOLD),
                    T("• Cada dato es validación exactamente 1 vez", 26),
                    T("• Lo típico: k = 5 o k = 10", 26),
                    T("• Va bien en muchos problemas de regresión", 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        freg = self.ficha("Regresión", "Predecir un NÚMERO (el precio de una casa). Clasificación = elegir una CLASE (fraude sí o no).", "🔢", MORADO).scale(0.75).to_edge(DOWN, buff=1.0)
        with self.voz("Resumen de K-Fold: cada dato hace de validación una sola vez, lo normal es k igual a cinco o a diez, y va bien en muchos problemas de regresión."):
            self.play(FadeIn(kf, shift=UP))
        with self.voz("Recuerda: regresión es predecir un número, como el precio de una vivienda. Clasificación es elegir una clase, como fraude sí o fraude no."):
            self.play(FadeIn(freg, shift=UP))
        self.limpiar()

        # Stratified
        self.decir("Pero en clasificación hay una trampa. Imagina veinticinco correos, de los que solo cinco son fraude. Los rojos.")
        rng = np.random.default_rng(3)
        colores = [ROJO] * 5 + [GRIS] * 20
        orden = list(range(25))
        correos = VGroup(*[Dot(radius=0.14, color=colores[i]) for i in orden]).arrange_in_grid(1, 25, buff=0.18).shift(UP * 2.4)
        self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in correos], lag_ratio=0.03))
        def cajas_folds(y, titulo, color):
            cs = VGroup(*[RoundedRectangle(corner_radius=0.1, width=2.0, height=0.75, stroke_color=color) for _ in range(5)]).arrange(RIGHT, buff=0.3).shift(UP * y + RIGHT * 0.9)
            t = T(titulo, 22, color=color).next_to(cs, LEFT, buff=0.25)
            return cs, t
        ck, tk = cajas_folds(1.0, "K-Fold\nal azar", NARANJA)
        cs_, ts_ = cajas_folds(-0.9, "Stratified\nK-Fold", VERDE)
        reparto_azar = [[0, 1, 5, 6, 7], [8, 9, 10, 11, 12], [2, 3, 4, 13, 14], [15, 16, 17, 18, 19], [20, 21, 22, 23, 24]]
        reparto_estr = [[0, 5, 6, 7, 8], [1, 9, 10, 11, 12], [2, 13, 14, 15, 16], [3, 17, 18, 19, 20], [4, 21, 22, 23, 24]]
        def colocar(cajas_, reparto):
            anims = []
            copia = correos.copy()
            for k, idxs in enumerate(reparto):
                for j, i in enumerate(idxs):
                    anims.append(copia[i].animate.move_to(cajas_[k].get_center() + RIGHT * (j - 2) * 0.36))
            return copia, anims
        cop1, an1 = colocar(ck, reparto_azar)
        with self.voz("Con K-Fold normal, el reparto es al azar. Y puede pasar esto: un fold con tres fraudes, otro con dos, y tres folds sin ningún fraude. En esos, el modelo no puede ni practicar ni demostrar que detecta fraudes."):
            self.play(FadeIn(ck), FadeIn(tk))
            self.play(*an1, run_time=2)
            self.play(*[Indicate(ck[k], color=ROJO) for k in [1, 3, 4]])
        cop2, an2 = colocar(cs_, reparto_estr)
        with self.voz("Stratified K-Fold, que significa por estratos, mantiene la proporción de clases en cada fold. Hay un veinte por ciento de fraudes, así que cada fold lleva un fraude y cuatro normales. Todos los folds se parecen al total."):
            self.play(FadeIn(cs_), FadeIn(ts_))
            self.play(*an2, run_time=2)
            self.play(*[Indicate(c, color=VERDE) for c in cs_])
        self.limpiar()
        sk = VGroup(T("Stratified K-Fold", 36, color=VERDE, weight=BOLD),
                    T("• Especialmente útil en clasificación", 26),
                    T("• Muy recomendable con clases desbalanceadas", 26),
                    T("• scikit-learn lo usa por defecto al clasificar", 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(UP * 1.0)
        fdes = self.ficha("Clases desbalanceadas", "Cuando una clase es mucho más rara que la otra: pocos fraudes entre muchos correos normales.", "⚖️", NARANJA).scale(0.75).to_edge(DOWN, buff=1.0)
        with self.voz("Stratified K-Fold es especialmente útil en clasificación, y muy recomendable cuando las clases están desbalanceadas. Y scikit-learn, la librería de Python que usas, ya lo hace por defecto cuando clasificas."):
            self.play(FadeIn(sk, shift=UP))
        with self.voz("Desbalanceadas significa que una clase es mucho más rara que la otra, como pocos fraudes entre muchísimos correos normales."):
            self.play(FadeIn(fdes, shift=UP))
        self.limpiar()
        tiempo = VGroup(*[Rectangle(width=1.4, height=0.6, fill_color=VERDE if i < 4 else AZUL, fill_opacity=0.5, stroke_color=WHITE) for i in range(5)]).arrange(RIGHT, buff=0)
        meses = VGroup(*[T(m, 22).move_to(r) for m, r in zip(["ene", "feb", "mar", "abr", "may"], tiempo)])
        ts = VGroup(T("TimeSeriesSplit", 34, color=AMARILLO, weight=BOLD), VGroup(tiempo, meses),
                    T("Con datos en el tiempo: entrena con el pasado, valida con el futuro.\nNo se puede mezclar al azar.", 26)).arrange(DOWN, buff=0.45)
        with self.voz("Y una frase más: si los datos van ordenados en el tiempo, como las ventas de cada mes, no se pueden mezclar al azar. Se usa TimeSeriesSplit: entrenas con el pasado y validas con el futuro, nunca al revés."):
            self.play(FadeIn(ts, shift=UP))
        self.limpiar()

        # ---------------- 8. BASELINE ----------------
        self.seccion(8, "Antes de nada: un baseline")
        fb = self.ficha("Baseline (línea base)", "Una solución tontísima de referencia. Tu modelo tiene que ganarle; si no, no sirve.", "📏", AMARILLO)
        with self.voz("Antes de buscar el mejor modelo, el profe pide crear un baseline, que significa línea base: una solución muy sencilla, casi tonta, que sirve de referencia. Tu modelo complicado tiene que ganarle con claridad."):
            self.play(FadeIn(fb, shift=UP))
        self.limpiar()
        perezoso = E("🦥", 90).shift(LEFT * 4.5 + UP * 0.8)
        cuad = VGroup(*[Square(0.42, fill_color=VERDE if i < 80 else ROJO, fill_opacity=0.8, stroke_width=0.5, stroke_color=FONDO) for i in range(100)]).arrange_in_grid(10, 10, buff=0.03).shift(RIGHT * 0.6 + UP * 0.6)
        tcl = T("Clasificación: decir siempre la clase que más sale", 28, color=AMARILLO).to_edge(UP, buff=0.9)
        ajusta(tcl)
        with self.voz("Baseline en clasificación: decir siempre la clase que más se repite, la mayoritaria. Si de cien casos ochenta son negativos, en verde, y el modelo dice siempre negativo..."):
            self.play(Write(tcl), FadeIn(perezoso))
            self.play(LaggedStart(*[FadeIn(q) for q in cuad], lag_ratio=0.01), run_time=2)
        r80 = T("80 % de aciertos\nsin aprender NADA", 30, color=VERDE, weight=BOLD).next_to(cuad, RIGHT, buff=0.5)
        with self.voz("...acierta el ochenta por ciento sin haber aprendido nada. Así que un modelo que saca un ochenta y uno no es una maravilla: apenas mejora al perezoso."):
            self.play(Write(r80))
            self.play(Wiggle(perezoso))
        self.limpiar()
        casas = VGroup(*[VGroup(E("🏠", 45), T(v, 22)) .arrange(DOWN, buff=0.08) for v in ["150", "180", "200", "220", "250", "300"]]).arrange(RIGHT, buff=0.45).shift(UP * 1.6)
        treg = T("Regresión: predecir siempre la media (o la mediana)", 28, color=AMARILLO).to_edge(UP, buff=0.75)
        ajusta(treg)
        med = T("Media = 1.300 ÷ 6 ≈ 216,7 mil €  → «todas valen 216,7»", 28, color=AZUL).shift(DOWN * 0.1)
        err = T("Se equivoca de media en 40 mil €: ese es el listón", 28, color=VERDE).shift(DOWN * 1.0)
        with self.voz("Baseline en regresión: predecir siempre la media, o la mediana, del train. Con las seis viviendas de tu ejercicio dos, en miles de euros."):
            self.play(Write(treg), LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in casas], lag_ratio=0.2))
        with self.voz("La media es unos doscientos dieciséis mil euros. El baseline dice que todas las casas valen eso. Y se equivoca de media en cuarenta mil euros. Tus modelos A y B, que fallaban unos diez mil, sí que le ganan de largo."):
            self.play(Write(med))
            self.play(Write(err))
        self.limpiar()
        tms = VGroup(E("🌳", 70), T("Baseline con modelo sencillo:\nregresión logística o árbol de decisión\ncon la configuración por defecto", 28)).arrange(RIGHT, buff=0.4).shift(UP * 0.8)
        fr2 = T("Un modelo complejo solo merece la pena\nsi mejora de forma ÚTIL una solución sencilla.", 30, color=AMARILLO).shift(DOWN * 1.2)
        with self.voz("Y el tercer tipo: un modelo sencillo, como una regresión logística o un árbol de decisión sin tocar nada, como primera referencia."):
            self.play(FadeIn(tms, shift=UP))
        with self.voz("La moraleja: un modelo complicado solo merece la pena si mejora de forma útil a una solución sencilla."):
            self.play(Write(fr2))
        self.limpiar()

        # ---------------- 9. PARÁMETROS E HIPERPARÁMETROS ----------------
        self.seccion(9, "Parámetros e hiperparámetros")
        horno = E("🔥", 90).shift(LEFT * 4.6 + UP * 0.6)
        mando = VGroup(T("Lo eliges TÚ antes:", 26, color=NARANJA), T("temperatura, tiempo", 26)).arrange(DOWN).shift(LEFT * 1 + UP * 1.3)
        pastel = VGroup(T("Pasa SOLO dentro del horno:", 26, color=AZUL), T("cómo sube la masa", 26)).arrange(DOWN).shift(RIGHT * 3.6 + UP * 1.3)
        with self.voz("Imagina que haces un bizcocho. Hay cosas que eliges tú antes de meterlo al horno: la temperatura y el tiempo. Y hay cosas que pasan solas dentro del horno: cómo sube la masa."):
            self.play(FadeIn(horno))
            self.play(FadeIn(mando, shift=DOWN * 0.2))
            self.play(FadeIn(pastel, shift=DOWN * 0.2))
        fpar = self.ficha("Parámetros", "Lo que el modelo APRENDE solo al entrenar.", "🧠", AZUL).scale(0.75).shift(RIGHT * 3.2 + DOWN * 1.1)
        fhip = self.ficha("Hiperparámetros", "Lo que TÚ eliges antes de entrenar.", "🎛️", NARANJA).scale(0.75).shift(LEFT * 3.0 + DOWN * 1.1)
        with self.voz("En machine learning pasa igual. Los hiperparámetros los eliges tú antes de entrenar, como la temperatura del horno. Los parámetros los aprende el modelo solo, a partir de los datos."):
            self.play(FadeIn(fhip, shift=UP))
            self.play(FadeIn(fpar, shift=UP))
        self.limpiar()
        col_p = VGroup(T("Parámetros (aprende solo)", 28, color=AZUL, weight=BOLD),
                       T("• Coeficientes de regresión\n   lineal o logística", 22),
                       T("• Divisiones y umbrales\n   de un árbol de decisión", 22),
                       T("• Centroides de K-means", 22),
                       T("• Pesos de una red neuronal", 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        col_h = VGroup(T("Hiperparámetros (eliges tú)", 28, color=NARANJA, weight=BOLD),
                       T("• k en KNN: cuántos vecinos", 22),
                       T("• max_depth: profundidad\n   máxima del árbol", 22),
                       T("• n_estimators: cuántos árboles\n   tiene el bosque", 22),
                       T("• C y gamma: regularización e\n   influencia de cada punto (SVM)", 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        cols = VGroup(col_p, col_h).arrange(RIGHT, buff=1.0, aligned_edge=UP).shift(UP * 0.6)
        ajusta(cols)
        with self.voz("Ejemplos de parámetros: los coeficientes de una regresión, las preguntas y los cortes de un árbol de decisión, los centroides de K-means y los pesos de una red neuronal. Todo eso sale solo al entrenar."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in col_p], lag_ratio=0.3), run_time=3)
        with self.voz("Ejemplos de hiperparámetros: la k de KNN, cuántos vecinos mira. Max depth, la profundidad máxima del árbol. N estimators, cuántos árboles tiene el random forest. Y C y gamma, dos mandos de otros modelos que controlan lo flexible que es la frontera."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in col_h], lag_ratio=0.3), run_time=3.5)
        regla = T("Los hiperparámetros se eligen con VALIDATION, nunca con test", 26, color=AMARILLO).to_edge(DOWN, buff=1.05)
        ajusta(regla)
        with self.voz("Elegir hiperparámetros también es parte de crear el modelo. Por eso se decide con los datos de validation, nunca con el test."):
            self.play(Write(regla))
        self.limpiar()

        # ---------------- 10. GRID / RANDOM / PIPELINE ----------------
        self.seccion(10, "Grid Search, Randomized Search y Pipeline")
        self.decir("¿Y cómo elijo los hiperparámetros? Probando. La forma más ordenada se llama Grid Search, búsqueda en rejilla: probar todas las combinaciones, como quien prueba todas las combinaciones de un candado.")
        cw, ch = 1.4, 0.75
        vals_c, vals_f = ["1", "5", "10"], ["3", "5", "10"]
        celdas = VGroup()
        for i in range(3):
            for j in range(3):
                celdas.add(Rectangle(width=cw, height=ch, stroke_color=GRIS, fill_color="#1e293b", fill_opacity=1).move_to(RIGHT * j * cw + DOWN * i * ch))
        celdas.move_to(LEFT * 2.6 + UP * 0.2)
        hc = VGroup(*[T(v, 26, color=AMARILLO).next_to(celdas[j], UP, buff=0.18) for j, v in enumerate(vals_c)])
        hf = VGroup(*[T(v, 26, color=AMARILLO).next_to(celdas[3 * i], LEFT, buff=0.25) for i, v in enumerate(vals_f)])
        tcol = T("min_samples_leaf", 22, color=GRIS).next_to(hc, UP, buff=0.15)
        tfil = T("max_depth", 22, color=GRIS).rotate(PI / 2).next_to(hf, LEFT, buff=0.15)
        with self.voz("Ejemplo de la diapositiva: un árbol de decisión con dos hiperparámetros. Max depth, la profundidad, con los valores tres, cinco y diez. Y min samples leaf, cuántos datos como mínimo hay en cada hoja, con uno, cinco y diez."):
            self.play(FadeIn(celdas), FadeIn(hc), FadeIn(hf), FadeIn(tcol), FadeIn(tfil))
        contador = T("Entrenamientos: 0", 30, color=AMARILLO).shift(RIGHT * 3.6 + UP * 1.6)
        expl_c = T("3 × 3 = 9 combinaciones\n× 5 folds de validación cruzada", 24).shift(RIGHT * 3.6 + UP * 0.4)
        with self.voz("Tres valores por tres valores: nueve combinaciones. Y cada combinación se evalúa con validación cruzada de cinco folds. O sea, cinco entrenamientos por casilla."):
            self.play(FadeIn(contador), FadeIn(expl_c))
            total = 0
            for k, c in enumerate(celdas):
                mini = VGroup(*[Square(0.17, fill_color=VERDE, fill_opacity=0.9, stroke_width=0) for _ in range(5)]).arrange(RIGHT, buff=0.05).move_to(c)
                total += 5
                self.play(LaggedStart(*[FadeIn(q, scale=0.3) for q in mini], lag_ratio=0.15),
                          Transform(contador, T(f"Entrenamientos: {total}", 30, color=AMARILLO).move_to(contador)), run_time=0.45)
        r45 = T("9 × 5 = 45 entrenamientos", 32, color=VERDE, weight=BOLD).shift(RIGHT * 3.6 + DOWN * 0.8)
        ajusta(r45, 5.5)
        best = SurroundingRectangle(celdas[4], color=VERDE, stroke_width=5, buff=0.02)
        with self.voz("Nueve por cinco: cuarenta y cinco entrenamientos. Al final, se elige la combinación con mejor nota media en la validación cruzada. Por ejemplo, profundidad cinco con mínimo cinco por hoja."):
            self.play(Write(r45))
            self.play(Create(best))
        self.limpiar()
        cg = codigo(["GridSearchCV(estimator, param_grid,", "             cv=5, scoring='f1')"], 26).shift(UP * 1.3)
        pasos_g = self.lista([("1️⃣", "Definir la rejilla: valores de cada hiperparámetro"),
                              ("2️⃣", "Evaluar cada combinación con validación cruzada"),
                              ("3️⃣", "Seleccionar la que tiene mejor métrica en CV")], size=26, buff=0.25).shift(DOWN * 0.9)
        with self.voz("En código se usa GridSearchCV. Estimator es el modelo. Param grid es la rejilla de valores. Cv igual a cinco, los cinco folds. Y scoring es la métrica con la que se puntúa; aquí F1, que verás en el vídeo de métricas."):
            self.play(FadeIn(cg))
        with self.voz("Tres pasos: definir la rejilla, evaluar cada combinación con validación cruzada, y quedarse con la mejor."):
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in pasos_g], lag_ratio=0.4), run_time=2.5)
        lim = T("Pega: con 4 hiperparámetros de 5 valores → 5×5×5×5 = 625 combinaciones × 5 folds = 3.125", 22, color=ROJO).to_edge(DOWN, buff=1.05)
        ajusta(lim)
        with self.voz("La pega: el número de combinaciones crece rapidísimo. Con cuatro hiperparámetros de cinco valores cada uno, salen seiscientas veinticinco combinaciones, más de tres mil entrenamientos."):
            self.play(Write(lim))
        self.limpiar()

        # Randomized
        def rejilla_ax(pos):
            a = Axes(x_range=[0, 1, 1], y_range=[0, 1, 1], x_length=3.4, y_length=3.0, tips=False, axis_config={"color": GRIS, "include_ticks": False}).move_to(pos)
            return a
        a1, a2 = rejilla_ax(LEFT * 3.2 + UP * 0.4), rejilla_ax(RIGHT * 3.2 + UP * 0.4)
        g_pts = [(x, y) for x in (0.2, 0.5, 0.8) for y in (0.2, 0.5, 0.8)]
        r_pts = [(0.12, 0.7), (0.27, 0.35), (0.38, 0.9), (0.46, 0.15), (0.58, 0.62), (0.66, 0.3), (0.74, 0.85), (0.86, 0.5), (0.93, 0.2)]
        d1 = VGroup(*[Dot(a1.c2p(x, y), color=AZUL, radius=0.09) for x, y in g_pts])
        d2 = VGroup(*[Dot(a2.c2p(x, y), color=MORADO, radius=0.09) for x, y in r_pts])
        t1 = T("Grid Search", 28, color=AZUL, weight=BOLD).next_to(a1, UP, buff=0.2)
        t2 = T("Randomized Search", 28, color=MORADO, weight=BOLD).next_to(a2, UP, buff=0.2)
        self.decir("La alternativa es Randomized Search, búsqueda aleatoria: en vez de probarlo todo, prueba combinaciones al azar dentro del espacio de búsqueda. Como probar platos al azar de una carta enorme en lugar de pedirlos todos.")
        with self.voz("Mira la diferencia. Con el mismo número de pruebas, nueve, la rejilla prueba siempre los mismos tres valores de cada mando. La aleatoria prueba nueve valores distintos de cada uno."):
            self.play(Create(a1), Create(a2), Write(t1), Write(t2))
            self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in d1], lag_ratio=0.1), LaggedStart(*[FadeIn(d, scale=0.3) for d in d2], lag_ratio=0.1), run_time=2)
        p1_ = VGroup(*[Line(a1.c2p(x, 0) + UP * 0.12, a1.c2p(x, 0) + DOWN * 0.12, color=AMARILLO, stroke_width=5) for x in (0.2, 0.5, 0.8)])
        p2_ = VGroup(*[Line(a2.c2p(x, 0) + UP * 0.12, a2.c2p(x, 0) + DOWN * 0.12, color=AMARILLO, stroke_width=5) for x, _ in r_pts])
        txp = VGroup(T("3 valores distintos", 22, color=AMARILLO).next_to(a1, DOWN, buff=0.25), T("9 valores distintos", 22, color=AMARILLO).next_to(a2, DOWN, buff=0.25))
        with self.voz("Si resulta que solo uno de los mandos importa de verdad, la búsqueda aleatoria lo explora mucho mejor gastando lo mismo."):
            self.play(Create(p1_), Create(p2_), FadeIn(txp))
        self.limpiar()
        cr = codigo(["RandomizedSearchCV(estimator,", "                   param_distributions,", "                   n_iter=20, cv=5)"], 24).shift(UP * 1.6)
        vent = self.lista([("🗺️", "Explora espacios de búsqueda muy grandes"),
                           ("🔢", "Tú controlas cuántas pruebas con n_iter"),
                           ("💸", "Buenas configuraciones con menos coste")], size=26, buff=0.25).shift(DOWN * 0.7)
        with self.voz("En código, RandomizedSearchCV. Param distributions es de dónde saca los valores al azar, y n iter igual a veinte significa: haz solo veinte pruebas. Cada una, con cinco folds."):
            self.play(FadeIn(cr))
        with self.voz("Ventajas: explora espacios enormes, tú decides cuántas pruebas haces, y encuentra buenas configuraciones gastando menos ordenador."):
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in vent], lag_ratio=0.4), run_time=2.5)
        av = T("Ojo: buscar más NO garantiza generalizar mejor", 26, color=AMARILLO).to_edge(DOWN, buff=1.05)
        with self.voz("Pero ojo: buscar más no garantiza generalizar mejor. Si pruebas miles de combinaciones, alguna puede ganar por pura suerte."):
            self.play(Write(av))
        self.limpiar()

        # Pipeline
        fpi = self.ficha("Pipeline (tubería)", "Una cadena de pasos que van siempre juntos y en orden: preparar los datos y luego el modelo.", "🏭", AZUL)
        with self.voz("Última herramienta de este bloque: el Pipeline, que significa tubería. Es una cadena de montaje que junta todos los pasos, preparar los datos y el modelo, para que vayan siempre juntos y en el mismo orden."):
            self.play(FadeIn(fpi, shift=UP))
        self.limpiar()
        etapas = [("Imputación", "rellenar huecos", "🩹", AZUL), ("Encoding", "texto → número", "🔤", MORADO),
                  ("Escalado", "misma medida", "📐", NARANJA), ("Modelo", "predice", "🤖", VERDE)]
        est = VGroup(*[caja(f"{a}\n{b}", c, w=2.6, h=1.6, size=22, emoji=e) for a, b, e, c in etapas]).arrange(RIGHT, buff=0.45).shift(UP * 1.6)
        fle = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.03, stroke_width=4, max_tip_length_to_length_ratio=0.4) for a, b in zip(est[:-1], est[1:])])
        with self.voz("Las cuatro estaciones del dibujo del profe. Imputación: rellenar los huecos vacíos. Encoding: convertir texto en números. Escalado: poner todo en la misma medida. Y al final, el modelo."):
            for i, e in enumerate(est):
                self.play(FadeIn(e, shift=RIGHT * 0.2), *([GrowArrow(fle[i - 1])] if i else []), run_time=0.7)
        filas_d = [("edad: ?   ciudad: Madrid   importe: 3.500", WHITE),
                   ("edad: 41   ciudad: Madrid   importe: 3.500", AZUL),
                   ("edad: 41   ciudad: 1   importe: 3.500", MORADO),
                   ("edad: 0,2   ciudad: 1   importe: 0,8", NARANJA),
                   ("→ fraude: NO", VERDE)]
        dato = T(filas_d[0][0], 26).shift(DOWN * 0.6)
        with self.voz("Mira un dato pasar por la tubería. Llega con la edad vacía, la ciudad escrita con letras y un importe grande."):
            self.play(FadeIn(dato, shift=UP))
        with self.voz("Imputación rellena la edad con la media. Encoding cambia Madrid por un número. Escalado deja los números pequeños. Y el modelo responde: no es fraude."):
            for k in range(1, 5):
                self.play(Indicate(est[k - 1], color=filas_d[k][1]), Transform(dato, T(filas_d[k][0], 26 if k < 4 else 32, color=filas_d[k][1]).move_to(dato)), run_time=0.9)
        self.limpiar()
        cp = codigo(["pipeline = Pipeline([", "    ('imputer', SimpleImputer()),", "    ('scaler',  StandardScaler()),",
                     "    ('model',   RandomForestClassifier())", "])", "scores = cross_val_score(pipeline, X, y, cv=5)"], 24).shift(UP * 1.0)
        self.play(FadeIn(cp))
        expl = [([0, 1, 2, 3, 4], "En código: un Pipeline con tres pasos. SimpleImputer rellena huecos, StandardScaler escala, y RandomForestClassifier es el modelo, un bosque de árboles."),
                ([5], "Y cross val score evalúa la tubería entera con validación cruzada de cinco folds."),
                ([1, 2], "Lo importante: en cada fold, el imputer y el scaler aprenden solo con el train de ese fold. Así los datos de validación no se cuelan nunca. El Pipeline evita el data leakage él solo."),
                ([0], "Y además garantiza que en producción se hace exactamente el mismo proceso que en desarrollo. Nadie se olvida de un paso.")]
        m = None
        for idx, texto in expl:
            nm = marca(VGroup(*[cp[1][i] for i in idx]))
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()

        # ---------------- 11. COMPARAR Y ELEGIR ----------------
        self.seccion(11, "Comparar modelos y elegir")
        pista = VGroup(E("🏃", 70), E("🏃", 70)).arrange(DOWN, buff=0.6).shift(LEFT * 4.5 + UP * 0.6)
        txt = VGroup(T("Uno corre cuesta abajo y con viento a favor...", 26), T("...el otro, cuesta arriba. ¿Es justa la carrera?", 26, color=ROJO)).arrange(DOWN, aligned_edge=LEFT, buff=0.5).next_to(pista, RIGHT, buff=0.6)
        with self.voz("Para comparar modelos hay que hacerlo de forma justa. Si un corredor va cuesta abajo y el otro cuesta arriba, ganar no demuestra nada."):
            self.play(FadeIn(pista))
            self.play(FadeIn(txt[0]), pista[0].animate.shift(RIGHT * 0.8))
            self.play(FadeIn(txt[1]))
        self.limpiar()
        justo = self.lista([("✅", "Mismo dataset"), ("✅", "Mismo protocolo de validación (mismos folds)"), ("✅", "Misma métrica"),
                            ("✅", "Mismo preprocesamiento"), ("✅", "Mirar la media Y la variabilidad")], size=28, buff=0.3)
        tj = T("Comparar de forma justa", 36, color=AMARILLO, weight=BOLD).to_edge(UP, buff=0.5)
        justo.next_to(tj, DOWN, buff=0.4)
        with self.voz("Las reglas del profe: mismo dataset, mismo protocolo de validación, o sea los mismos folds; misma métrica; mismo preprocesamiento; y mirar no solo la media, sino también cuánto varía."):
            self.play(Write(tj))
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in justo], lag_ratio=0.5), run_time=4)
        self.limpiar()
        anchos = [3.2, 2.0, 2.2, 2.4, 2.6]
        filas_t = [["Modelo", "Variabilidad", "Velocidad", "¿Se entiende?", ""],
                   ["Regresión logística", "baja", "muy rápido", "mucho", ""],
                   ["Árbol de decisión", "baja", "rápido", "mucho", ""],
                   ["Random Forest", "media", "moderado", "a medias", ""],
                   ["XGBoost", "media", "variable", "menos", ""]]
        tabla = VGroup()
        for i, fila in enumerate(filas_t):
            fg_ = VGroup()
            for j, (txt_, w) in enumerate(zip(fila[:4], anchos[:4])):
                r = Rectangle(width=w, height=0.62, stroke_color=GRIS, stroke_width=1, fill_color="#334155" if i == 0 else "#1e293b", fill_opacity=1)
                t_ = T(txt_, 22, color=AMARILLO if i == 0 else WHITE)
                if t_.width > w - 0.15:
                    t_.scale_to_fit_width(w - 0.15)
                fg_.add(VGroup(r, t_.move_to(r)))
            fg_.arrange(RIGHT, buff=0)
            tabla.add(fg_)
        tabla.arrange(DOWN, buff=0).shift(UP * 0.7)
        nt = T("Valores orientativos: depende siempre del problema y los datos", 22, color=GRIS).next_to(tabla, DOWN, buff=0.3)
        with self.voz("El profe pone esta tabla con cuatro modelos que ya conoces. No solo importa la nota: también cuánto varía entre folds, lo rápido que responde y si se entiende por qué decide lo que decide."):
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.1) for f in tabla], lag_ratio=0.25), run_time=2.5)
        with self.voz("La regresión logística y el árbol son rápidos y fáciles de explicar. El random forest y el XGBoost suelen acertar más, pero son más lentos y más difíciles de entender. Y son valores orientativos: depende de cada problema."):
            self.play(Indicate(VGroup(tabla[1], tabla[2]), color=VERDE))
            self.play(Indicate(VGroup(tabla[3], tabla[4]), color=NARANJA))
            self.play(FadeIn(nt))
        fint = self.ficha("Interpretabilidad", "Poder explicar POR QUÉ el modelo decide algo. Un árbol se puede leer; un bosque de 500 árboles, no.", "🔎", AZUL).scale(0.65).to_edge(DOWN, buff=1.0)
        self.play(FadeOut(nt))
        with self.voz("A eso de entender por qué decide se le llama interpretabilidad. Un árbol de decisión se puede leer como un esquema. Un bosque de quinientos árboles, no."):
            self.play(FadeIn(fint, shift=UP))
        self.limpiar()

        crit = self.lista([("🎯", "Rendimiento (métrica en validation)"), ("🔁", "Generalización (estable entre folds)"),
                           ("🔎", "Interpretabilidad"), ("⚡", "Velocidad de respuesta"),
                           ("💰", "Memoria y coste"), ("🚀", "Facilidad de despliegue")], size=26, buff=0.25)
        tc = T("Seleccionar es aceptar compromisos", 36, color=AMARILLO, weight=BOLD).to_edge(UP, buff=0.4)
        crit.next_to(tc, DOWN, buff=0.35)
        fdesp = self.ficha("Desplegar", "Poner el modelo a funcionar de verdad, en una app o un servidor.", "🚀", MORADO).scale(0.6).to_edge(DOWN, buff=1.0).to_edge(RIGHT, buff=0.3)
        with self.voz("Y ahora la gran idea de la diapositiva treinta y ocho: seleccionar un modelo es aceptar compromisos. Hay que mirar seis cosas: la nota en validation, que sea estable entre folds, que se pueda explicar, lo rápido que responde, lo que cuesta en memoria y dinero, y lo fácil que es de desplegar."):
            self.play(Write(tc))
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in crit], lag_ratio=0.4), run_time=4)
        with self.voz("Desplegar significa poner el modelo a funcionar de verdad, por ejemplo dentro de una app."):
            self.play(FadeIn(fdesp, shift=UP))
        self.limpiar()

        modA = VGroup(T("Modelo A", 32, color=AZUL, weight=BOLD), T("Aciertos: 92,0 %", 28), T("Responde en: 5 ms", 28), T("¿Se entiende?: Sí", 28)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        modB = VGroup(T("Modelo B", 32, color=MORADO, weight=BOLD), T("Aciertos: 92,5 %", 28), T("Responde en: 300 ms", 28), T("¿Se entiende?: No", 28)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        dos = VGroup(modA, modB).arrange(RIGHT, buff=2.4).shift(UP * 1.0)
        bal = E("⚖️", 90).move_to(dos.get_center())
        with self.voz("El ejemplo del profe. Modelo A: noventa y dos por ciento de aciertos, responde en cinco milisegundos, y se puede explicar."):
            self.play(FadeIn(modA, shift=RIGHT * 0.3), FadeIn(bal))
        with self.voz("Modelo B: noventa y dos y medio, medio punto más. Pero tarda trescientos milisegundos, sesenta veces más, y nadie entiende por qué decide lo que decide."):
            self.play(FadeIn(modB, shift=LEFT * 0.3))
            self.play(Indicate(modB[1], color=VERDE), Indicate(modB[2], color=ROJO), Indicate(modB[3], color=ROJO))
        preg = T("¿Compensa ese 0,5 % extra?", 32, color=AMARILLO).shift(DOWN * 1.3)
        with self.voz("¿Compensa ese medio punto? Casi siempre, no. Si tienes que revisar millones de correos al momento y explicar por qué bloqueas uno, te quedas con el A. El mejor modelo depende del problema real, no solo del ranking de una métrica."):
            self.play(Write(preg))
            self.play(Rotate(bal, angle=0.25), run_time=0.6)
            self.play(Circumscribe(modA, color=VERDE))
        self.limpiar()

        # ---------------- 12. EL TEST AL FINAL ----------------
        self.seccion(12, "El test se usa al final")
        pasos = [("Modelos\ncandidatos", AZUL), ("Validación\ncruzada", AZUL), ("Ajuste de\nhiperparámetros", NARANJA), ("Modelo\nseleccionado", VERDE), ("Test", ROJO)]
        cjt = VGroup(*[caja(t, c, w=2.3, h=1.2, size=22) for t, c in pasos]).arrange(RIGHT, buff=0.35).shift(UP * 1.6)
        flt = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.03, stroke_width=4, max_tip_length_to_length_ratio=0.4) for a, b in zip(cjt[:-1], cjt[1:])])
        candado = E("🔒", 55).next_to(cjt[4], DOWN, buff=0.25)
        with self.voz("Volvemos al principio, con el camino completo. Varios modelos candidatos, validación cruzada, ajuste de hiperparámetros, y el modelo seleccionado. Todo eso, sin tocar el test."):
            self.play(FadeIn(cjt[4]), FadeIn(candado))
            for i in range(4):
                self.play(FadeIn(cjt[i], shift=RIGHT * 0.2), GrowArrow(flt[i]) if i < 4 else Wait(0), run_time=0.7)
        abierto = E("🔓", 55).move_to(candado)
        with self.voz("Y solo entonces, una única vez, abrimos el test, para confirmar la nota final del modelo elegido."):
            self.play(Transform(candado, abierto), Indicate(cjt[4], color=ROJO))
        regla = VGroup(T("Validation sirve para DECIDIR.", 34, color=NARANJA, weight=BOLD), T("Test sirve para CONFIRMAR.", 34, color=VERDE, weight=BOLD)).arrange(DOWN, buff=0.3).shift(DOWN * 0.9)
        with self.voz("La regla fundamental: validation sirve para decidir. Test sirve para confirmar."):
            self.play(Write(regla[0]))
            self.play(Write(regla[1]))
        self.limpiar()
        self.decir("¿Y por qué tanto cuidado? Porque si miras la nota del test una y otra vez para tomar decisiones, el test deja de ser independiente. Es como repetir el mismo examen final diez veces: al final te sabes las preguntas, y el diez ya no demuestra nada.")
        errores = VGroup(
            VGroup(E("❌", 40), T("Normalizar ANTES de separar", 26), T("→ data leakage", 24, color=ROJO)).arrange(RIGHT, buff=0.3),
            VGroup(E("❌", 40), T("Usar el test muchas veces para elegir configuración", 26), T("→ el test deja de valer", 24, color=ROJO)).arrange(RIGHT, buff=0.3),
            VGroup(E("❌", 40), T("Comparar modelos con particiones distintas", 26), T("→ carrera injusta", 24, color=ROJO)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(UP * 0.9)
        ajusta(errores)
        te = T("Ejercicio 3: los 3 errores del equipo", 32, color=AMARILLO, weight=BOLD).to_edge(UP, buff=0.4)
        arreglos = VGroup(T("✔ Separar primero, fit solo con train (o Pipeline)", 24, color=VERDE),
                          T("✔ Decidir con validation o validación cruzada; test una vez al final", 24, color=VERDE),
                          T("✔ Mismos folds, misma métrica y mismo preprocesamiento para todos", 24, color=VERDE)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).next_to(errores, DOWN, buff=0.45)
        ajusta(arreglos)
        with self.voz("En el ejercicio tres de tu práctica salían tres errores del equipo. Uno: normalizar antes de separar. Eso es data leakage, lo vimos en el paso tres."):
            self.play(Write(te))
            self.play(FadeIn(errores[0], shift=RIGHT * 0.2))
        with self.voz("Dos: usar el test repetidamente para elegir la configuración. El test ha influido en las decisiones y ya no es una nota limpia."):
            self.play(FadeIn(errores[1], shift=RIGHT * 0.2))
        with self.voz("Tres: comparar modelos con particiones distintas. Es la carrera injusta: uno pudo tener folds más fáciles que otro."):
            self.play(FadeIn(errores[2], shift=RIGHT * 0.2))
        with self.voz("Y las soluciones: separar primero y aprender el preprocesado solo con el train, o usar un Pipeline. Decidir con validation. Y comparar a todos con los mismos folds, la misma métrica y el mismo preprocesado."):
            self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.1) for a in arreglos], lag_ratio=0.5), run_time=3)
        self.limpiar()

        # ---------------- PUENTE A DEEP LEARNING ----------------
        pilares = VGroup(*[caja(t, c, w=2.35, h=1.5, size=22, emoji=e) for t, c, e in [
            ("Generalización", VERDE, "🌍"), ("Validación", NARANJA, "✂️"), ("Métricas", GRIS, "📏"),
            ("Ajuste", AZUL, "🎛️"), ("Selección", MORADO, "⚖️")]]).arrange(RIGHT, buff=0.25).shift(UP * 1.7)
        tp = T("De evaluar modelos a entrenar redes neuronales", 32, color=AMARILLO, weight=BOLD).to_edge(UP, buff=0.3)
        ajusta(tp)
        with self.voz("La última diapositiva junta todo en cinco ideas: generalizar, validar con los papeles bien repartidos, elegir métricas, ajustar con búsquedas y pipelines, y seleccionar equilibrando nota y límites reales."):
            self.play(Write(tp))
            self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in pilares], lag_ratio=0.25), run_time=3)
        chips = VGroup(*[caja(t, AMARILLO, w=2.0, h=0.65, size=22) for t in ["Loss", "Optimizer", "Epoch", "Batch", "Validation Loss", "Early Stopping"]])
        chips.arrange_in_grid(2, 3, buff=(0.4, 0.3)).shift(DOWN * 0.8)
        with self.voz("Y todo esto se aplica igual en deep learning, el siguiente bloque. Allí verás estas palabras: loss, optimizer, epoch, batch, validation loss y early stopping. Por ejemplo, early stopping es parar de entrenar justo en el punto óptimo de la curva que hemos visto: cuando validation deja de mejorar."):
            self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in chips], lag_ratio=0.2), run_time=3)
            self.play(Indicate(chips[5]))
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "Train aprende · Validation decide · Test confirma (solo al final)",
            "Reparto orientativo: 70 % / 15 % / 15 %",
            "Separa ANTES de preprocesar: scaler.fit solo con train",
            "Data leakage: escalar antes, elegir variables con todo, variables del futuro",
            "Generalizar = funcionar con datos nuevos, no memorizar",
            "Underfitting (alto sesgo) · Overfitting (alta varianza)",
            "Ejercicio 3: A 99/72 overfitting · B 86/84 bien · C 65/63 underfitting",
            "Validación cruzada: K-Fold, Stratified K-Fold, TimeSeriesSplit",
            "Baseline: clase mayoritaria, media, o modelo sencillo",
            "Hiperparámetros: Grid Search (9 × 5 = 45), Randomized Search, Pipeline",
            "Comparar de forma justa y elegir con compromisos (92 % en 5 ms gana)",
        ])
        with self.voz("Resumen. Train sirve para aprender, validation para decidir y test para confirmar, solo al final. Un reparto típico es setenta, quince, quince. Y siempre separas antes de preprocesar, para que no haya data leakage."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:4]], lag_ratio=0.4))
        with self.voz("Lo que buscamos es generalizar. Ni underfitting, demasiado simple, ni overfitting, que memoriza. Como los modelos C y A de tu ejercicio. El bueno era el B."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[4:7]], lag_ratio=0.4))
        with self.voz("Para medir bien, validación cruzada y un baseline. Para ajustar, Grid Search o Randomized Search dentro de un Pipeline. Y para elegir, una comparación justa aceptando compromisos."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[7:]], lag_ratio=0.4))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("💪", 120), T("¡Ya sabes evaluar y elegir modelos!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. En el siguiente vídeo veremos las métricas: la matriz de confusión, precision, recall, el MAE y compañía. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
