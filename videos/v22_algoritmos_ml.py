from base import *
import textwrap


# ---------------------------------------------------------------- helpers propios
def encaja(m, w=12.8, h=5.9, centro=UP * 0.5):
    if m.width > w:
        m.scale_to_fit_width(w)
    if m.height > h:
        m.scale_to_fit_height(h)
    m.move_to(centro)
    return m


def dos_fichas(f1, f2, centro=UP * 0.5):
    g = VGroup(f1, f2).arrange(DOWN, buff=0.35)
    return encaja(g, h=5.8, centro=centro)


def plano(xr=(0, 10), yr=(0, 10), w=6.4, h=4.8, xl="", yl="", paso=None):
    px = paso[0] if paso else (xr[1] - xr[0]) / 5
    py = paso[1] if paso else (yr[1] - yr[0]) / 5
    ax = Axes(x_range=[xr[0], xr[1], px], y_range=[yr[0], yr[1], py],
              x_length=w, y_length=h, tips=False, axis_config={"color": GRIS})
    etq = VGroup()
    if xl:
        etq.add(T(xl, 20, color=GRIS).next_to(ax.x_axis, DOWN, buff=0.12))
    if yl:
        etq.add(T(yl, 20, color=GRIS).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.12))
    return ax, etq


def puntos(ax, coords, color, r=0.08):
    return VGroup(*[Dot(ax.c2p(x, y), radius=r, color=color) for x, y in coords])


def caja(titulo, lineas, color, ancho=6.0, size=22, tsize=28, emoji=None, wrap=40):
    t = T(titulo, tsize, color=color, weight=BOLD)
    if emoji:
        t = VGroup(E(emoji, tsize + 14), t).arrange(RIGHT, buff=0.2)
    filas = []
    for l in lineas:
        filas += textwrap.wrap(l, wrap) or [" "]
    ls = VGroup(*[T(l, size) for l in filas]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    cuerpo = VGroup(t, ls).arrange(DOWN, aligned_edge=LEFT, buff=0.2) if lineas else VGroup(t)
    if cuerpo.width > ancho - 0.4:
        cuerpo.scale_to_fit_width(ancho - 0.4)
    r = RoundedRectangle(corner_radius=0.2, width=ancho, height=cuerpo.height + 0.45,
                         stroke_color=color, fill_color="#1e293b", fill_opacity=1)
    cuerpo.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.2)
    return VGroup(r, cuerpo)


def ventajas(pros, contras, wrap=36):
    def col(tit, items, marca, color):
        t = T(tit, 32, color=color, weight=BOLD)
        filas = VGroup()
        for it in items:
            ls = textwrap.wrap(it, wrap)
            f = VGroup(*[T((marca + "  " if i == 0 else "     ") + l, 21) for i, l in enumerate(ls)]).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            filas.add(f)
        filas.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        g = VGroup(t, filas).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        if g.width > 5.9:
            g.scale_to_fit_width(5.9)
        r = RoundedRectangle(corner_radius=0.25, width=6.2, height=g.height + 0.5, stroke_color=color,
                             fill_color="#1e293b", fill_opacity=1)
        g.move_to(r)
        return VGroup(r, g)
    a = col("Ventajas", pros, "✔", VERDE)
    b = col("Limitaciones", contras, "✖", ROJO)
    h = max(a[0].height, b[0].height)
    for c in (a, b):
        c[0].stretch_to_fit_height(h)
        c[1].align_to(c[0], UP).shift(DOWN * 0.25)
    g = VGroup(a, b).arrange(RIGHT, buff=0.35, aligned_edge=UP)
    encaja(g, h=5.9, centro=UP * 0.45)
    return a, b


def flecha(a, b, color=GRIS, sw=4):
    return Arrow(a, b, buff=0.1, stroke_width=sw, color=color, max_tip_length_to_length_ratio=0.18)


def kmeans_pasos(P, C, iters=6):
    """Devuelve lista de (asignación, centroides) por iteración."""
    hist = []
    C = np.array(C, dtype=float)
    for _ in range(iters):
        d = ((P[:, None, :] - C[None, :, :]) ** 2).sum(-1)
        a = d.argmin(1)
        nuevo = np.array([P[a == k].mean(0) if (a == k).any() else C[k] for k in range(len(C))])
        hist.append((a, C.copy(), nuevo))
        if np.allclose(nuevo, C, atol=1e-3):
            break
        C = nuevo
    return hist


def cruz(color, s=0.22):
    return VGroup(Line(UL * s, DR * s, stroke_width=7, color=color), Line(UR * s, DL * s, stroke_width=7, color=color))


class Video(Clase):
    def construct(self):
        rng = np.random.default_rng(7)

        # ================= PORTADA =================
        self.portada("MP3 · Programació d'IA  ·  RA2  ·  Vídeo de repaso", "Algoritmos de Machine Learning: el mapa", "🗺️")
        self.decir("Hola Pau. Este vídeo te explica el PowerPoint del profe que se llama Algoritmos de Machine Learning. Es como un mapa: vas a conocer los algoritmos más importantes, para qué sirve cada uno y cómo escoger.")
        self.decir("Los árboles de decisión, Random Forest y XGBoost tienen su propio vídeo. Aquí solo los nombraremos en el mapa. Y, como siempre, cada palabra rara te la explico con un ejemplo de la vida diaria.")
        self.limpiar()

        obj = self.lista([
            ("⚙️", "Cómo aprenden los algoritmos por dentro"),
            ("🧭", "Diferenciar clasificación, regresión y clustering"),
            ("🎛️", "Parámetros e hiperparámetros de cada uno"),
            ("⚖️", "Ventajas, limitaciones y requisitos"),
            ("🎯", "Elegir el algoritmo adecuado para cada problema"),
        ], size=28, buff=0.32)
        tit = T("Objetivos del PowerPoint", 38, color=AMARILLO, weight=BOLD)
        g = encaja(VGroup(tit, obj).arrange(DOWN, buff=0.5))
        with self.voz("El profe se marca cinco objetivos. Entender cómo aprende cada algoritmo, saber qué tipo de problema resuelve, conocer sus ajustes, saber cuándo funciona bien y cuándo no, y, sobre todo, saber elegir el adecuado."):
            self.play(Write(tit))
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in obj], lag_ratio=0.3), run_time=4)
        self.limpiar()

        plan = [("1", "Algoritmo y modelo"), ("2", "El mapa de algoritmos"), ("3", "Cómo escoger un algoritmo"),
                ("4", "Regresión lineal"), ("5", "Regresión logística"), ("6", "KNN (repaso)"),
                ("7", "SVM"), ("8", "Naive Bayes"), ("9", "K-means"), ("10", "DBSCAN y PCA")]
        cols = VGroup()
        for parte in (plan[:5], plan[5:]):
            cols.add(VGroup(*[VGroup(T(n + ".", 30, color=AMARILLO, weight=BOLD), T(t, 30)).arrange(RIGHT, buff=0.25) for n, t in parte]).arrange(DOWN, aligned_edge=LEFT, buff=0.38))
        cols.arrange(RIGHT, buff=1.2, aligned_edge=UP)
        encaja(cols)
        with self.voz("Este es el plan: diez paradas. Primero las ideas generales, luego cada algoritmo, uno por uno, con dibujos."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for c in cols for f in c], lag_ratio=0.15), run_time=4)
        self.limpiar()

        # ================= 1. ALGORITMO Y MODELO =================
        self.seccion(1, "Algoritmo y modelo: la receta y el pastel")
        ingr = VGroup(E("🥚", 60), E("🥛", 60), E("🌾", 60)).arrange(DOWN, buff=0.25).shift(LEFT * 5.3 + UP * 0.3)
        t_ingr = T("datos", 26, color=AZUL).next_to(ingr, DOWN, buff=0.2)
        receta = VGroup(E("📜", 80), T("receta", 26, color=AMARILLO)).arrange(DOWN, buff=0.2).shift(LEFT * 2.4 + UP * 0.3)
        chef = VGroup(E("👨‍🍳", 90), T("cocinar", 26, color=NARANJA)).arrange(DOWN, buff=0.2).shift(RIGHT * 0.6 + UP * 0.3)
        pastel = VGroup(E("🎂", 90), T("pastel", 26, color=VERDE)).arrange(DOWN, buff=0.2).shift(RIGHT * 3.7 + UP * 0.3)
        f1 = flecha(ingr.get_right(), receta.get_left())
        f2 = flecha(receta.get_right(), chef.get_left())
        f3 = flecha(chef.get_right(), pastel.get_left())
        with self.voz("Empezamos con dos palabras que se confunden mucho: algoritmo y modelo. Piensa en hacer un pastel. Tienes ingredientes, que son los datos."):
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in ingr], lag_ratio=0.3), FadeIn(t_ingr))
        with self.voz("Tienes una receta, que dice los pasos a seguir. Esa receta es el algoritmo."):
            self.play(GrowArrow(f1), FadeIn(receta, shift=RIGHT))
        with self.voz("Sigues la receta con esos ingredientes, cocinas, y lo que sale del horno es el pastel. Cocinar es entrenar, y el pastel es el modelo."):
            self.play(GrowArrow(f2), FadeIn(chef, shift=RIGHT))
            self.play(GrowArrow(f3), FadeIn(pastel, scale=0.5))
        nuevo = T("¡listo para comer!\n= predecir", 24, color=VERDE).next_to(pastel, RIGHT, buff=0.3)
        with self.voz("Y el pastel ya se puede comer. Con el modelo pasa igual: ya está listo para usarse con datos nuevos y hacer predicciones."):
            self.play(FadeIn(nuevo, shift=LEFT * 0.2))
        self.limpiar()

        fa = self.ficha("Algoritmo", "El procedimiento, la receta, que se usa para aprender patrones a partir de los datos.", "📜", AMARILLO)
        fm = self.ficha("Modelo", "El resultado del entrenamiento: una función lista para predecir. El pastel ya hecho.", "🎂", VERDE)
        dos_fichas(fa, fm)
        with self.voz("Así lo pone el profe. Algoritmo: el procedimiento que se usa para aprender patrones a partir de los datos. Un patrón es algo que se repite, como que las casas grandes suelen ser más caras."):
            self.play(FadeIn(fa, shift=UP))
        with self.voz("Modelo: el resultado de entrenar. Una función, o sea, una máquina de respuestas: le metes un dato y te devuelve una predicción."):
            self.play(FadeIn(fm, shift=UP))
        self.limpiar()

        pasos = [("Datos preparados", "limpiar y transformar", "🧹", AZUL), ("Selección", "elegir el algoritmo", "🎯", AMARILLO),
                 ("Entrenamiento", "aprender patrones", "🏋️", NARANJA), ("Modelo", "función lista", "🤖", MORADO),
                 ("Predicción", "resultados nuevos", "🔮", VERDE)]
        cajas = VGroup()
        for t, d, e, c in pasos:
            cuerpo = VGroup(E(e, 55), T(t, 22, color=c, weight=BOLD), T(d, 18, color=GRIS)).arrange(DOWN, buff=0.15)
            r = RoundedRectangle(corner_radius=0.2, width=2.25, height=2.3, stroke_color=c, fill_color="#1e293b", fill_opacity=1)
            cuerpo.move_to(r)
            cajas.add(VGroup(r, cuerpo))
        cajas.arrange(RIGHT, buff=0.38).shift(UP * 0.6)
        fls = VGroup(*[flecha(a.get_right(), b.get_left(), sw=3) for a, b in zip(cajas[:-1], cajas[1:])])
        tit = T("Del dataset al algoritmo", 34, color=AMARILLO, weight=BOLD).to_edge(UP, buff=0.4)
        with self.voz("El profe lo dibuja como un camino de cinco pasos. Uno: preparar los datos, limpiarlos y transformarlos. Dos: elegir el algoritmo."):
            self.play(Write(tit))
            self.play(FadeIn(cajas[0], shift=RIGHT), GrowArrow(fls[0]), FadeIn(cajas[1], shift=RIGHT))
        with self.voz("Tres: entrenar, que el algoritmo aprenda de los datos. Cuatro: sale el modelo. Y cinco: usarlo para predecir datos nuevos."):
            self.play(GrowArrow(fls[1]), FadeIn(cajas[2], shift=RIGHT))
            self.play(GrowArrow(fls[2]), FadeIn(cajas[3], shift=RIGHT))
            self.play(GrowArrow(fls[3]), FadeIn(cajas[4], shift=RIGHT))
        bola = Dot(cajas[0].get_left() + LEFT * 0.3, radius=0.14, color=AMARILLO)
        self.play(FadeIn(bola))
        self.play(bola.animate.move_to(cajas[4].get_right() + RIGHT * 0.3), run_time=2, rate_func=linear)
        self.play(FadeOut(bola))
        div = VGroup(E("🎂", 55), E("🍪", 55), E("🥞", 55)).arrange(RIGHT, buff=0.5)
        tdiv = T("Mismos ingredientes, recetas distintas → resultados distintos", 26, color=AMARILLO)
        gdiv = VGroup(div, tdiv).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=1.15)
        with self.voz("Y una idea más de esta diapositiva: la diversidad. Con los mismos ingredientes puedes hacer un pastel, galletas o tortitas. Con los mismos datos, algoritmos distintos aprenden patrones distintos. Por eso se prueban varios."):
            self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in div], lag_ratio=0.3), Write(tdiv))
        self.limpiar()

        fp = self.ficha("Parámetros", "Los números que el algoritmo aprende SOLO a partir de los datos. Ej.: cuánto sube el precio por cada m².", "🧮", AZUL)
        fh = self.ficha("Hiperparámetros", "Los ajustes que eliges TÚ antes de entrenar. Como la temperatura y el tiempo del horno.", "🎛️", NARANJA)
        dos_fichas(fp, fh)
        with self.voz("Otras dos palabras que salen en los objetivos. Parámetros: los números que el algoritmo aprende él solito mirando los datos. Por ejemplo, cuánto sube el precio de un piso por cada metro cuadrado."):
            self.play(FadeIn(fp, shift=UP))
        with self.voz("Hiperparámetros: los ajustes que eliges tú antes de entrenar, como la temperatura y el tiempo del horno. El horno no los decide: los pones tú. Cada algoritmo tiene los suyos, y los iremos viendo."):
            self.play(FadeIn(fh, shift=UP))
        self.limpiar()

        # ================= 2. EL MAPA =================
        self.seccion(2, "El mapa de algoritmos")
        familias = [
            ("Regresión", "📈", AZUL, ["Regresión lineal", "Árbol de regresión", "Random Forest Regressor", "Gradient Boosting"]),
            ("Clasificación", "🏷️", VERDE, ["Regresión logística", "KNN", "SVM", "Naive Bayes", "Árbol de decisión", "Random Forest", "XGBoost"]),
            ("No supervisado", "🧩", MORADO, ["K-means", "DBSCAN", "Clustering jerárquico", "PCA", "Detección de anomalías"]),
        ]
        cols = VGroup()
        for nom, e, c, algs in familias:
            cab = VGroup(E(e, 46), T(nom, 30, color=c, weight=BOLD)).arrange(RIGHT, buff=0.2)
            items = VGroup(*[T("• " + a, 22) for a in algs]).arrange(DOWN, aligned_edge=LEFT, buff=0.17)
            cuerpo = VGroup(cab, items).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            r = RoundedRectangle(corner_radius=0.25, width=4.1, height=4.9, stroke_color=c, fill_color="#1e293b", fill_opacity=1)
            cuerpo.move_to(r).align_to(r, UP).shift(DOWN * 0.3)
            cols.add(VGroup(r, cuerpo))
        cols.arrange(RIGHT, buff=0.25).move_to(DOWN * 0.15)
        with self.voz("Este es el mapa del profe. Divide los algoritmos en tres familias, según el tipo de problema que resuelven."):
            self.play(LaggedStart(*[FadeIn(c[0]) for c in cols], lag_ratio=0.3))
        with self.voz("Regresión, para predecir un número. Aquí están la regresión lineal y versiones de árboles para números."):
            self.play(FadeIn(cols[0][1], shift=DOWN * 0.2))
        with self.voz("Clasificación, para predecir una categoría. Regresión logística, KNN, SVM, Naive Bayes, y los árboles, Random Forest y XGBoost."):
            self.play(FadeIn(cols[1][1], shift=DOWN * 0.2))
        with self.voz("Y no supervisado, cuando no tenemos la respuesta correcta: K-means, DBSCAN, clustering jerárquico, PCA y detección de anomalías."):
            self.play(FadeIn(cols[2][1], shift=DOWN * 0.2))
        arboles = [cols[0][1][1][i] for i in (1, 2, 3)] + [cols[1][1][1][i] for i in (4, 5, 6)]
        with self.voz("Todo lo que tiene que ver con árboles, que te marco en gris, lo verás en el otro vídeo. Aquí nos centramos en el resto."):
            self.play(*[a.animate.set_color(GRIS).set_opacity(0.55) for a in arboles])
            self.play(*[Indicate(a, color=GRIS, scale_factor=1.05) for a in arboles])
        self.limpiar()

        fr = self.ficha("Regresión", "Predecir un NÚMERO. Ej.: el precio de un piso, la temperatura de mañana.", "📈", AZUL)
        fc = self.ficha("Clasificación", "Predecir una CATEGORÍA, una etiqueta. Ej.: spam o no spam; ¿esta visita acabará en compra?", "🏷️", VERDE)
        dos_fichas(fr, fc)
        with self.voz("Regresión significa predecir un número, como el precio de un piso o la temperatura de mañana. Ojo, que la palabra regresión no tiene nada que ver con volver atrás."):
            self.play(FadeIn(fr, shift=UP))
        with self.voz("Clasificación es predecir una categoría, o sea, meter cada cosa en un cajón. Spam o no spam. O, como en tu práctica de la tienda online: ¿esta visita acabará en compra, sí o no?"):
            self.play(FadeIn(fc, shift=UP))
        self.limpiar()
        fs = self.ficha("Supervisado", "Aprende con ejemplos que traen la respuesta correcta. Como estudiar con el solucionario.", "👩‍🏫", AMARILLO)
        fn = self.ficha("No supervisado", "Sin respuestas. Busca grupos o estructura él solo. Como ordenar calcetines sin que nadie te diga cómo.", "🧦", MORADO)
        dos_fichas(fs, fn)
        with self.voz("Regresión y clasificación son aprendizaje supervisado: los ejemplos traen la respuesta correcta, como estudiar con el solucionario al lado."):
            self.play(FadeIn(fs, shift=UP))
        with self.voz("En el no supervisado no hay respuestas. El algoritmo busca grupos él solo, como cuando ordenas un cajón de calcetines y los juntas por colores sin que nadie te diga los grupos. Agrupar así se llama clustering."):
            self.play(FadeIn(fn, shift=UP))
        self.limpiar()

        # ================= 3. CÓMO ESCOGER =================
        self.seccion(3, "¿Cómo escoger un algoritmo?")
        fv = self.ficha("Variable objetivo", "La columna que quieres predecir: la respuesta. Ej.: la columna «precio» o la columna «compra».", "🎯", ROJO)
        encaja(fv)
        with self.voz("Para escoger, la primera pregunta usa una palabra nueva: la variable objetivo. Es la columna de tu tabla que quieres predecir, la respuesta. Por ejemplo, la columna precio, o la columna compra sí o no."):
            self.play(FadeIn(fv, shift=UP))
        self.limpiar()

        def nodo(txt, color, w=3.6, h=1.0, size=24):
            r = RoundedRectangle(corner_radius=0.2, width=w, height=h, stroke_color=color, fill_color="#1e293b", fill_opacity=1)
            return VGroup(r, T(txt, size, color=color).move_to(r))
        q1 = nodo("¿Hay variable objetivo?", AMARILLO, w=4.4).move_to(UP * 2.3 + LEFT * 1.5)
        ns = nodo("No supervisado", MORADO, w=3.4).move_to(UP * 0.4 + RIGHT * 3.6)
        q2 = nodo("¿Qué tipo de respuesta?", AMARILLO, w=4.4).move_to(UP * 0.4 + LEFT * 3.2)
        nr = nodo("Regresión", AZUL, w=3.0).move_to(DOWN * 1.6 + LEFT * 5.0)
        nc = nodo("Clasificación", VERDE, w=3.0).move_to(DOWN * 1.6 + LEFT * 1.4)
        a1 = Arrow(q1.get_bottom(), q2.get_top(), buff=0.08, color=GRIS, stroke_width=4)
        a2 = Arrow(q1.get_right(), ns.get_top(), buff=0.08, color=GRIS, stroke_width=4)
        a3 = Arrow(q2.get_bottom(), nr.get_top(), buff=0.08, color=GRIS, stroke_width=4)
        a4 = Arrow(q2.get_bottom(), nc.get_top(), buff=0.08, color=GRIS, stroke_width=4)
        l1 = T("sí", 22, color=VERDE).next_to(a1, LEFT, buff=0.1)
        l2 = T("no", 22, color=ROJO).next_to(a2.get_center(), UR, buff=0.05)
        l3 = T("número", 22, color=AZUL).next_to(a3.get_center(), LEFT, buff=0.1)
        l4 = T("categoría", 22, color=VERDE).next_to(a4.get_center(), RIGHT, buff=0.1)
        with self.voz("Y ahora el diagrama de decisión del profe. Primera pregunta: ¿tengo variable objetivo? ¿Tengo la respuesta que quiero predecir?"):
            self.play(FadeIn(q1, shift=DOWN * 0.2))
        with self.voz("Si no la tengo, es un problema no supervisado: buscar grupos."):
            self.play(GrowArrow(a2), FadeIn(l2), FadeIn(ns, shift=RIGHT * 0.2))
        with self.voz("Si sí la tengo, segunda pregunta: ¿qué tipo de respuesta es? Si es un número, regresión. Si es una categoría, clasificación."):
            self.play(GrowArrow(a1), FadeIn(l1), FadeIn(q2, shift=DOWN * 0.2))
            self.play(GrowArrow(a3), FadeIn(l3), FadeIn(nr))
            self.play(GrowArrow(a4), FadeIn(l4), FadeIn(nc))
        ejemplos = [("🏠", "precio de un piso", [q1, q2, nr]), ("🛒", "¿la visita compra?", [q1, q2, nc]), ("👥", "agrupar clientes", [q1, ns])]
        voces = ["Probemos. Quiero predecir el precio de un piso. ¿Hay respuesta? Sí, el precio. ¿Es un número? Sí. Pues regresión.",
                 "Quiero saber si una visita a la tienda online acaba en compra. Hay respuesta, y es una categoría: sí o no. Clasificación.",
                 "Quiero agrupar a mis clientes en tipos, pero nadie me ha dicho qué tipos hay. No hay respuesta. No supervisado."]
        for (e, txt, camino), v in zip(ejemplos, voces):
            ico = VGroup(E(e, 60), T(txt, 22, color=WHITE)).arrange(DOWN, buff=0.1).move_to(RIGHT * 4.3 + UP * 2.4)
            with self.voz(v):
                self.play(FadeIn(ico, scale=0.6))
                for n in camino:
                    self.play(ico.animate.scale(0.7).next_to(n, UP, buff=0.05) if n is camino[-1] else Indicate(n[0], color=WHITE), run_time=0.9)
                self.play(camino[-1][0].animate.set_fill(camino[-1][1].get_color(), opacity=0.3), run_time=0.5)
            self.play(FadeOut(ico), camino[-1][0].animate.set_fill("#1e293b", opacity=1), run_time=0.5)
        self.limpiar()

        fact = [("📊", "Cantidad de datos", "Algunos necesitan muchos ejemplos; otros van bien con pocos.", AZUL),
                ("🔍", "Interpretabilidad", "¿Hay que poder explicar la decisión o solo acertar?", VERDE),
                ("📏", "Linealidad", "¿La relación es una recta o algo más complicado?", NARANJA),
                ("⚡", "Recursos y velocidad", "Tiempo de entrenamiento, memoria y potencia del ordenador.", MORADO)]
        tarjetas = VGroup(*[caja(t, [d], c, ancho=6.1, emoji=e, wrap=38) for e, t, d, c in fact])
        tarjetas.arrange_in_grid(2, 2, buff=0.3)
        tit = T("Factores adicionales", 34, color=AMARILLO, weight=BOLD)
        encaja(VGroup(tit, tarjetas).arrange(DOWN, buff=0.35))
        with self.voz("Después del diagrama, el profe da cuatro factores más para escoger. Uno: la cantidad de datos. Algunos algoritmos necesitan muchísimos ejemplos; otros funcionan bien con pocos."):
            self.play(Write(tit), FadeIn(tarjetas[0], shift=UP * 0.2))
        with self.voz("Dos: la interpretabilidad. ¿Tienes que poder explicar por qué el modelo decide algo? Un banco que te niega un préstamo tiene que poder decirte por qué."):
            self.play(FadeIn(tarjetas[1], shift=UP * 0.2))
        with self.voz("Tres: la linealidad. ¿La relación entre los datos se dibuja con una recta, o es algo más retorcido?"):
            self.play(FadeIn(tarjetas[2], shift=UP * 0.2))
        with self.voz("Y cuatro: los recursos. Cuánto tarda en entrenar, cuánta memoria gasta y qué ordenador necesitas."):
            self.play(FadeIn(tarjetas[3], shift=UP * 0.2))
        self.limpiar()
        fi = self.ficha("Interpretable", "Que se puede explicar por qué ha decidido algo. Como un profe que te enseña el examen corregido, no solo la nota.", "🔍", VERDE)
        fl = self.ficha("Lineal", "Que se dibuja con una recta: cada metro cuadrado de más suma siempre lo mismo al precio.", "📏", NARANJA)
        dos_fichas(fi, fl)
        with self.voz("Interpretable quiere decir que se entiende por qué decide. Como un profe que te enseña el examen corregido, y no solo te dice la nota."):
            self.play(FadeIn(fi, shift=UP))
        with self.voz("Y lineal quiere decir que se dibuja con una línea recta: cada metro cuadrado de más suma siempre la misma cantidad al precio."):
            self.play(FadeIn(fl, shift=UP))
        self.limpiar()

        # ================= 4. REGRESIÓN LINEAL =================
        self.seccion(4, "Regresión lineal")
        fco = self.ficha("Valor continuo", "Un número que puede tomar cualquier valor, con decimales: 194.350 €, 21,7 grados...", "🌡️", AZUL)
        encaja(fco, centro=UP * 1.6)
        usos = self.lista([("🏠", "Vivienda: precio según superficie y zona"), ("💡", "Energía: consumo de un edificio"),
                           ("💶", "Ventas: ingresos del próximo mes"), ("🌤️", "Temperatura: previsión del tiempo")], size=26, buff=0.22)
        usos.next_to(fco, DOWN, buff=0.4)
        with self.voz("Primer algoritmo: la regresión lineal. Predice un valor numérico continuo usando una relación en línea recta. Continuo significa que puede ser cualquier número, con decimales, como un precio o una temperatura."):
            self.play(FadeIn(fco, shift=UP))
        with self.voz("Ejemplos del profe: el precio de una vivienda, el consumo de energía de un edificio, las ventas del mes que viene o la temperatura de mañana."):
            self.play(LaggedStart(*[FadeIn(u, shift=RIGHT * 0.3) for u in usos], lag_ratio=0.3), run_time=3)
        self.limpiar()

        ax, etq = plano((0, 160), (0, 400), w=7.2, h=4.6, xl="superficie (m²)", yl="precio (miles de €)", paso=(40, 100))
        VGroup(ax, etq).shift(LEFT * 2.4 + DOWN * 0.1)
        xs = np.array([35, 45, 55, 62, 70, 80, 88, 96, 105, 115, 125, 138, 150])
        ys = 50 + 1.8 * xs + np.array([25, -30, 18, -22, 30, -12, 28, -35, 10, 35, -25, 15, -20])
        dots = puntos(ax, zip(xs, ys), AZUL, r=0.09)
        with self.voz("Vamos a dibujarlo. Cada punto es una vivienda. Hacia la derecha, más metros cuadrados. Hacia arriba, más precio. Estos son los datos reales."):
            self.play(Create(ax), FadeIn(etq))
            self.play(LaggedStart(*[FadeIn(d, scale=2) for d in dots], lag_ratio=0.1), run_time=2.5)
        b0 = ValueTracker(260)
        b1 = ValueTracker(0.2)
        recta = always_redraw(lambda: ax.plot(lambda x: b0.get_value() + b1.get_value() * x, x_range=[0, 158], color=AMARILLO, stroke_width=5))
        res = always_redraw(lambda: VGroup(*[Line(ax.c2p(x, y), ax.c2p(x, b0.get_value() + b1.get_value() * x), color=ROJO, stroke_width=3) for x, y in zip(xs, ys)]))
        err = always_redraw(lambda: VGroup(T("error total", 22, color=ROJO),
                                           T(f"{sum(abs(y - b0.get_value() - b1.get_value() * x) for x, y in zip(xs, ys)):.0f}", 40, color=ROJO, weight=BOLD)).arrange(DOWN, buff=0.1).move_to(RIGHT * 4.6 + DOWN * 1.2))
        leyenda = VGroup(VGroup(Dot(color=AZUL), T("datos reales", 22)).arrange(RIGHT, buff=0.2),
                         VGroup(Line(LEFT * 0.25, RIGHT * 0.25, color=AMARILLO, stroke_width=5), T("recta del modelo", 22)).arrange(RIGHT, buff=0.2),
                         VGroup(Line(DOWN * 0.2, UP * 0.2, color=ROJO, stroke_width=4), T("residuo = error", 22)).arrange(RIGHT, buff=0.2)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 4.6 + UP * 1.4)
        with self.voz("El modelo es una recta. Para cualquier superficie, la recta te dice el precio que predice. Pero esta primera recta es malísima."):
            self.play(Create(recta), FadeIn(leyenda[0]), FadeIn(leyenda[1]))
        with self.voz("Estas rayas rojas son los residuos: la distancia en vertical entre cada casa real y la recta. O sea, cuánto se equivoca el modelo con cada casa."):
            self.play(Create(res), FadeIn(leyenda[2]), FadeIn(err))
        with self.voz("El algoritmo va girando y moviendo la recta hasta encontrar la que hace los errores lo más pequeños posible. Fíjate cómo baja el error total."):
            self.play(b0.animate.set_value(50), b1.animate.set_value(1.8), run_time=5)
        with self.voz("Esta es la mejor recta. No pasa exactamente por ninguna casa, pero queda lo más cerca posible de todas a la vez."):
            self.play(Indicate(recta, color=VERDE))
        self.limpiar()

        piezas = [("ŷ", AMARILLO), ("=", WHITE), ("b₀", AZUL), ("+", WHITE), ("b₁", NARANJA), ("·", WHITE), ("x", VERDE)]
        eq = VGroup(*[T(p, 72, color=c) for p, c in piezas]).arrange(RIGHT, buff=0.3).move_to(UP * 2.2)
        with self.voz("Esa recta tiene una ecuación, y es la que pone el profe: y con gorrito igual a be cero más be uno por equis. Parece chino, pero vamos pieza a pieza."):
            self.play(Write(eq), run_time=2)
        expl = [(6, "x · variable de entrada", "El dato que conoces: los metros cuadrados.", VERDE,
                 "Equis es la variable de entrada: el dato que ya conoces y usas para predecir. Aquí, los metros cuadrados del piso."),
                (2, "b₀ · intercepto", "El punto de partida: el valor cuando x vale 0.", AZUL,
                 "Be cero se llama intercepto. Es el punto de partida de la recta: lo que valdría si equis fuera cero. Como la bajada de bandera de un taxi: lo pagas aunque no te hayas movido."),
                (4, "b₁ · pendiente", "Cuánto cambia ŷ por cada unidad más de x.", NARANJA,
                 "Be uno es la pendiente: cuánto sube la predicción por cada unidad más de equis. En el taxi, sería el precio por kilómetro."),
                (0, "ŷ · predicción", "El valor que estima el modelo. El gorrito = «estimado».", AMARILLO,
                 "Y la y con gorrito es la predicción: el valor que calcula el modelo. El gorrito significa estimado, para no confundirlo con el precio real.")]
        m = None
        txt = None
        for i, tt, dd, c, v in expl:
            nm = SurroundingRectangle(eq[i], color=c, buff=0.12, stroke_width=4)
            nt = VGroup(T(tt, 32, color=c, weight=BOLD), T(dd, 26)).arrange(DOWN, buff=0.2).move_to(UP * 0.2)
            with self.voz(v):
                if m is None:
                    self.play(Create(nm), FadeIn(nt))
                    m, txt = nm, nt
                else:
                    self.play(Transform(m, nm), FadeOut(txt), FadeIn(nt))
                    txt = nt
                if i == 2:
                    taxi = VGroup(E("🚕", 60), T("bajada de bandera", 22, color=AZUL)).arrange(RIGHT, buff=0.2).move_to(DOWN * 1.4)
                    self.play(FadeIn(taxi, shift=LEFT))
                if i == 4:
                    self.play(Transform(taxi, VGroup(E("🚕", 60), T("+ precio por kilómetro", 22, color=NARANJA)).arrange(RIGHT, buff=0.2).move_to(DOWN * 1.4)))
        self.play(FadeOut(txt), FadeOut(m), FadeOut(taxi))
        self.decir("Be cero y be uno son los parámetros de este modelo: los dos números que el algoritmo aprende mirando los datos.")
        self.play(eq.animate.scale(0.6).move_to(UP * 2.6))
        dat = VGroup(T("b₀ = 50.000 €", 30, color=AZUL), T("b₁ = 1.800 € por m²", 30, color=NARANJA), T("x = 80 m²", 30, color=VERDE)).arrange(RIGHT, buff=0.7).move_to(UP * 1.5)
        with self.voz("Ahora el ejemplo del profe. Be cero vale cincuenta mil euros. Be uno, mil ochocientos euros por metro cuadrado: cada metro de más sube el precio mil ochocientos euros. ¿Cuánto costaría un piso de ochenta metros?"):
            self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.2) for d in dat], lag_ratio=0.4), run_time=2.5)
        c1 = T("ŷ = 50.000 + 1.800 × 80", 46).move_to(UP * 0.2)
        c2 = T("ŷ = 50.000 + 144.000", 46).move_to(UP * 0.2)
        c3 = T("ŷ = 194.000 €", 56, color=AMARILLO, weight=BOLD).move_to(UP * 0.2)
        with self.voz("Sustituimos: cincuenta mil más mil ochocientos por ochenta."):
            self.play(Write(c1))
        with self.voz("Mil ochocientos por ochenta son ciento cuarenta y cuatro mil."):
            self.play(TransformMatchingShapes(c1, c2))
        with self.voz("Y cincuenta mil más ciento cuarenta y cuatro mil: ciento noventa y cuatro mil euros. Esa es la predicción."):
            self.play(TransformMatchingShapes(c2, c3))
        self.limpiar()

        ax, etq = plano((0, 160), (0, 400), w=7.2, h=4.6, xl="superficie (m²)", yl="precio (miles de €)", paso=(40, 100))
        VGroup(ax, etq).shift(LEFT * 1.5 + DOWN * 0.1)
        rr = ax.plot(lambda x: 50 + 1.8 * x, x_range=[0, 158], color=AMARILLO, stroke_width=5)
        v1 = DashedLine(ax.c2p(80, 0), ax.c2p(80, 194), color=VERDE)
        h1 = DashedLine(ax.c2p(80, 194), ax.c2p(0, 194), color=AMARILLO)
        p0 = Dot(ax.c2p(0, 50), color=AZUL, radius=0.11)
        tp0 = T("50.000 € (b₀)", 22, color=AZUL).next_to(p0, RIGHT, buff=0.15).shift(UP * 0.2)
        t80 = T("80 m²", 22, color=VERDE).next_to(ax.c2p(80, 0), DOWN, buff=0.35)
        t194 = T("194.000 €", 24, color=AMARILLO, weight=BOLD).next_to(ax.c2p(80, 194), UL, buff=0.15)
        with self.voz("En el dibujo se ve muy claro. La recta empieza en cincuenta mil, que es be cero. Subes por los ochenta metros, tocas la recta, miras a la izquierda, y ahí está: ciento noventa y cuatro mil."):
            self.play(Create(ax), FadeIn(etq), Create(rr))
            self.play(FadeIn(p0, scale=2), FadeIn(tp0))
            self.play(Create(v1), FadeIn(t80))
            self.play(Create(h1), Write(t194))
        self.limpiar()

        a, b = ventajas(["Fácil de entender e interpretar", "Entrena muy rápido", "Sus coeficientes (b₀, b₁) se interpretan directamente",
                         "Buen modelo de referencia (baseline)", "Va bien si la relación es más o menos lineal"],
                        ["No captura relaciones complejas o curvas", "Sensible a valores extremos (outliers)",
                         "Se lía con variables muy parecidas entre sí", "No sirve si la relación es claramente no lineal"])
        with self.voz("Ventajas de la regresión lineal: es muy fácil de entender, entrena rapidísimo, y sus números se interpretan directamente: mil ochocientos euros por metro. Y funciona bien cuando la relación es más o menos una recta."):
            self.play(FadeIn(a, shift=RIGHT * 0.3))
        with self.voz("Limitaciones: no sabe dibujar curvas, le afectan mucho los valores extremos, y se lía cuando dos variables dicen casi lo mismo. Ahora te enseño cada cosa."):
            self.play(FadeIn(b, shift=LEFT * 0.3))
        self.limpiar()
        fb = self.ficha("Baseline (modelo de referencia)", "Un modelo sencillo que sirve de listón. Si uno complicado no lo supera, no vale la pena.", "📏", VERDE)
        encaja(fb)
        with self.voz("Baseline significa modelo de referencia. Es el listón mínimo: si un modelo muy complicado no supera a la sencilla regresión lineal, no merece la pena usarlo."):
            self.play(FadeIn(fb, shift=UP))
        self.limpiar()

        axA, _ = plano((0, 10), (0, 10), w=5.6, h=3.8)
        axB, _ = plano((0, 10), (0, 10), w=5.6, h=3.8)
        axA.move_to(LEFT * 3.3 + DOWN * 0.1)
        axB.move_to(RIGHT * 3.3 + DOWN * 0.1)
        ptsA = [(1, 2), (2, 2.6), (3, 3.1), (4, 3.9), (5, 4.4), (6, 5.2), (7, 5.6), (8, 6.4)]
        dA = puntos(axA, ptsA, AZUL)
        rA = axA.plot(lambda x: 1.3 + 0.63 * x, x_range=[0, 10], color=AMARILLO)
        rA2 = axA.plot(lambda x: 0.2 + 1.0 * x, x_range=[0, 9.8], color=ROJO)
        out = Dot(axA.c2p(9, 9.8), color=ROJO, radius=0.12)
        tA = T("Un outlier tira de la recta", 24, color=ROJO).next_to(axA, UP, buff=0.2)
        ptsB = [(x, 0.35 * (x - 5) ** 2 + 1) for x in np.linspace(0.5, 9.5, 11)]
        dB = puntos(axB, ptsB, AZUL)
        rB = axB.plot(lambda x: 3.6, x_range=[0, 10], color=AMARILLO)
        cB = axB.plot(lambda x: 0.35 * (x - 5) ** 2 + 1, x_range=[0.3, 9.7], color=VERDE, stroke_width=3)
        tB = T("Datos en curva: la recta no sirve", 24, color=ROJO).next_to(axB, UP, buff=0.2)
        fo = self.ficha("Outlier (valor extremo)", "Un dato rarísimo, muy lejos del resto. Ej.: un piso de 80 m² que costó 2 millones.", "🦄", ROJO)
        with self.voz("Mira. Aquí la recta encaja bien. Pero añadimos una casa rarísima, carísima. Ese punto se llama outlier, valor extremo, y tira de la recta hacia él, estropeándola para todos los demás."):
            self.play(Create(axA), FadeIn(dA), Create(rA), Write(tA))
            self.play(FadeIn(out, scale=3))
            self.play(Transform(rA, rA2), run_time=1.5)
        with self.voz("Y si los datos forman una curva, como una sonrisa, una recta nunca podrá seguirlos. Haría falta otro algoritmo."):
            self.play(Create(axB), FadeIn(dB), Write(tB))
            self.play(Create(rB))
            self.play(Create(cB))
        self.play(FadeOut(VGroup(axA, axB, dA, dB, rA, rB, cB, out, tA, tB)))
        fo.scale(0.85).move_to(UP * 1.6)
        fcor = self.ficha("Variables muy correlacionadas", "Dos columnas que dicen casi lo mismo, como «metros cuadrados» y «número de habitaciones». El modelo no sabe a cuál dar el mérito.", "👯", NARANJA).scale(0.85)
        dos_fichas(fo, fcor)
        with self.voz("Resumiendo: un outlier es un dato rarísimo, muy lejos de los demás."):
            self.play(FadeIn(fo, shift=UP))
        with self.voz("Y variables muy correlacionadas son dos columnas que dicen casi lo mismo, como los metros cuadrados y el número de habitaciones. El modelo no sabe a cuál darle el mérito, y sus números se vuelven raros. A esto el profe lo llama multicolinealidad."):
            self.play(FadeIn(fcor, shift=UP))
        self.limpiar()

        # ================= 5. REGRESIÓN LOGÍSTICA =================
        self.seccion(5, "Regresión logística")
        aviso = VGroup(T("Se llama «regresión»...", 36), T("...pero sirve para CLASIFICAR", 40, color=VERDE, weight=BOLD)).arrange(DOWN, buff=0.3).move_to(UP * 1.6)
        with self.voz("Segundo algoritmo, y con trampa en el nombre: la regresión logística. Aunque se llama regresión, se usa para clasificar. Es como el pez gato: ni es gato ni maúlla."):
            self.play(FadeIn(aviso[0]))
            self.play(FadeIn(aviso[1], scale=1.2))
        usos = VGroup(*[VGroup(E(e, 55), T(t, 22)).arrange(DOWN, buff=0.15) for e, t in
                        [("📧", "spam / no spam"), ("🚪", "abandona / se queda"), ("💳", "fraude / no fraude"), ("🩺", "enfermo / sano")]]).arrange(RIGHT, buff=0.8).move_to(DOWN * 0.9)
        with self.voz("Es el algoritmo de referencia para problemas binarios, que significa con solo dos respuestas posibles. Spam o no spam, un cliente que se va o se queda, fraude o no fraude, enfermo o sano."):
            self.play(LaggedStart(*[FadeIn(u, shift=UP * 0.3) for u in usos], lag_ratio=0.3), run_time=3)
        self.limpiar()
        flujo = VGroup(VGroup(E("💳", 60), T("datos", 22)).arrange(DOWN, buff=0.1),
                       VGroup(T("probabilidad", 26, color=AMARILLO), T("0,82", 44, color=AMARILLO, weight=BOLD)).arrange(DOWN, buff=0.1),
                       VGroup(T("umbral 0,5", 26, color=NARANJA), T("0,82 ≥ 0,5", 30)).arrange(DOWN, buff=0.1),
                       VGroup(T("clase", 26, color=ROJO), T("FRAUDE", 36, color=ROJO, weight=BOLD)).arrange(DOWN, buff=0.1)).arrange(RIGHT, buff=1.0).move_to(UP * 0.5)
        fls = VGroup(*[flecha(a.get_right(), b.get_left()) for a, b in zip(flujo[:-1], flujo[1:])])
        with self.voz("¿Cómo funciona? En dos pasos. Primero, calcula una probabilidad entre cero y uno. Por ejemplo: esta compra tiene un cero coma ochenta y dos de probabilidad de ser fraude, o sea, un ochenta y dos por ciento."):
            self.play(FadeIn(flujo[0]), GrowArrow(fls[0]), FadeIn(flujo[1]))
        with self.voz("Segundo, compara esa probabilidad con un umbral, un límite. Si la pasa, dice clase uno: fraude. Si no, clase cero: no fraude."):
            self.play(GrowArrow(fls[1]), FadeIn(flujo[2]))
            self.play(GrowArrow(fls[2]), FadeIn(flujo[3], scale=1.3))
        self.limpiar()

        ax, _ = plano((-6, 6), (0, 1), w=8, h=4.2, paso=(2, 0.5))
        ax.move_to(LEFT * 1.6 + DOWN * 0.2)
        nums = VGroup(
            T("0", 22, color=GRIS).next_to(ax.c2p(-6, 0), LEFT, buff=0.15), T("0,5", 22, color=GRIS).next_to(ax.c2p(-6, 0.5), LEFT, buff=0.15),
            T("1", 22, color=GRIS).next_to(ax.c2p(-6, 1), LEFT, buff=0.15))
        tx = T("puntuación (cualquier número)", 20, color=GRIS).next_to(ax, DOWN, buff=0.15)
        ty = T("probabilidad", 20, color=GRIS).rotate(PI / 2).next_to(nums, LEFT, buff=0.15)
        sig = ax.plot(lambda x: 1 / (1 + np.exp(-x)), color=AZUL, stroke_width=6)
        tsig = T("Sigmoide", 34, color=AZUL, weight=BOLD).next_to(ax, UP, buff=0.15)
        with self.voz("Para sacar esa probabilidad usa una curva con forma de ese que se llama sigmoide. Por dentro, el modelo calcula una puntuación que puede ser cualquier número, negativo o enorme."):
            self.play(Create(ax), FadeIn(nums), FadeIn(tx), FadeIn(ty), Write(tsig))
            self.play(Create(sig), run_time=2)
        z = ValueTracker(-5)
        pto = always_redraw(lambda: Dot(ax.c2p(z.get_value(), 1 / (1 + np.exp(-z.get_value()))), radius=0.13, color=AMARILLO))
        lect = always_redraw(lambda: VGroup(T(f"puntuación: {z.get_value():+.1f}".replace(".", ","), 26),
                                            T(f"probabilidad: {1 / (1 + np.exp(-z.get_value())):.2f}".replace(".", ","), 30, color=AMARILLO, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(RIGHT * 4.6 + UP * 0.3))
        with self.voz("La sigmoide la aplasta entre cero y uno. Puntuaciones muy negativas dan una probabilidad casi cero. Puntuaciones muy positivas, casi uno. Y una puntuación de cero da justo cero coma cinco: cincuenta por ciento."):
            self.play(FadeIn(pto), FadeIn(lect))
            self.play(z.animate.set_value(0), run_time=2.5)
            self.wait(0.5)
            self.play(z.animate.set_value(5), run_time=2.5)
        self.decir("Es como un exprimidor: entra cualquier número, y sale siempre algo entre cero y uno que podemos leer como una probabilidad.")
        self.limpiar()

        probs = ["0,10", "0,20", "0,49", "0,51", "0,65", "0,90"]
        tabla = VGroup()
        for p in probs:
            c = int(float(p.replace(",", ".")) >= 0.5)
            tabla.add(VGroup(T(p, 30), T(f"clase {c}", 26, color=ROJO if c else VERDE)).arrange(DOWN, buff=0.25))
        tabla.arrange(RIGHT, buff=0.7).move_to(UP * 0.8)
        cab = VGroup(T("probabilidad", 22, color=GRIS), T("decisión", 22, color=GRIS)).arrange(DOWN, buff=0.35).next_to(tabla, LEFT, buff=0.4)
        corte = DashedLine(UP * 0.6, DOWN * 0.6, color=NARANJA).move_to((tabla[2].get_center() + tabla[3].get_center()) / 2)
        tumb = T("umbral 0,50", 24, color=NARANJA).next_to(corte, UP, buff=0.1)
        fu = self.ficha("Umbral", "El límite a partir del cual dices «sí». Como la nota de corte para aprobar.", "🚧", NARANJA).scale(0.75).to_edge(DOWN, buff=1.0)
        with self.voz("La tabla del profe, con umbral cero coma cinco. Cero coma diez, cero coma veinte y cero coma cuarenta y nueve: clase cero. Cero coma cincuenta y uno, cero coma sesenta y cinco y cero coma noventa: clase uno."):
            self.play(FadeIn(cab), LaggedStart(*[FadeIn(t, shift=DOWN * 0.2) for t in tabla], lag_ratio=0.25), run_time=3)
            self.play(Create(corte), FadeIn(tumb))
        with self.voz("El umbral es como la nota de corte para aprobar: a partir de ahí dices que sí."):
            self.play(FadeIn(fu, shift=UP))
        self.limpiar()

        # Fraude de la práctica de Pau
        datos = [("T1", 0.95, 1), ("T2", 0.82, 0), ("T3", 0.76, 1), ("T4", 0.68, 0), ("T5", 0.58, 1), ("T6", 0.54, 0),
                 ("T7", 0.46, 0), ("T8", 0.41, 1), ("T9", 0.35, 0), ("T10", 0.27, 1), ("T11", 0.19, 0), ("T12", 0.08, 0)]
        nl = NumberLine(x_range=[0, 1, 0.1], length=11.5, color=GRIS, include_numbers=False).move_to(UP * 0.3)
        marcas = VGroup(T("0", 22, color=GRIS).next_to(nl.n2p(0), DOWN, buff=0.15), T("1", 22, color=GRIS).next_to(nl.n2p(1), DOWN, buff=0.15))
        tit = T("Tu práctica: 12 transacciones, ¿fraude?", 30, color=AMARILLO, weight=BOLD).move_to(UP * 2.9)
        u = ValueTracker(0.5)
        bolas = VGroup()
        etqs = VGroup()
        for i, (n, p, real) in enumerate(datos):
            d = Dot(nl.n2p(p), radius=0.13)
            bolas.add(d)
            lab = VGroup(T(n, 18), T("F" if real else "·", 18, color=ROJO if real else GRIS)).arrange(DOWN, buff=0.04)
            lab.next_to(d, UP if i % 2 == 0 else DOWN, buff=0.18)
            etqs.add(lab)
        def recolor(m):
            for d, (n, p, real) in zip(m, datos):
                d.set_color(ROJO if p >= u.get_value() else VERDE)
        bolas.add_updater(recolor)
        linea_u = always_redraw(lambda: DashedLine(nl.n2p(u.get_value()) + DOWN * 1.1, nl.n2p(u.get_value()) + UP * 1.1, color=NARANJA, stroke_width=4))
        t_u = always_redraw(lambda: T(f"umbral {u.get_value():.1f}".replace(".", ","), 24, color=NARANJA, weight=BOLD).next_to(nl.n2p(u.get_value()) + UP * 1.1, UP, buff=0.05))
        def resumen_u():
            v = u.get_value()
            marc = sum(p >= v - 1e-9 for _, p, _ in datos)
            pill = sum(p >= v - 1e-9 and r for _, p, r in datos)
            return VGroup(T(f"marca como fraude: {marc}", 26, color=ROJO), T(f"fraudes de verdad atrapados: {pill} de 5", 26, color=AMARILLO)).arrange(RIGHT, buff=0.8).move_to(DOWN * 1.9)
        res_u = always_redraw(resumen_u)
        ley = T("F = era fraude de verdad", 20, color=ROJO).to_corner(UR, buff=0.4).shift(DOWN * 0.5)
        with self.voz("Vamos con tu práctica de evaluación: doce transacciones con la probabilidad que dio el modelo. Las que eran fraude de verdad las marco con una efe. Con umbral cero coma cinco, se marcan como fraude de la T1 a la T6."):
            self.play(Write(tit), Create(nl), FadeIn(marcas), FadeIn(ley))
            self.play(LaggedStart(*[FadeIn(VGroup(b, e)) for b, e in zip(bolas, etqs)], lag_ratio=0.1), run_time=2)
            self.play(Create(linea_u), FadeIn(t_u), FadeIn(res_u))
        with self.voz("El profe dice: el umbral no siempre es cero coma cinco. Si lo bajo a cero coma tres, marco muchas más. Atrapo más fraudes, cuatro de cinco, a cambio de más falsas alarmas. Esto interesa cuando que se te escape uno sale muy caro, como un fraude o una enfermedad."):
            self.play(u.animate.set_value(0.3), run_time=2.5)
        with self.voz("Si lo subo a cero coma siete, solo marco las que está muy seguro. Casi no hay falsas alarmas, pero se escapan más fraudes: solo atrapo dos."):
            self.play(u.animate.set_value(0.7), run_time=2.5)
        bolas.clear_updaters()
        self.limpiar()
        ffn = self.ficha("Falso negativo", "El modelo dice «no» y era «sí»: un fraude que se escapa. Umbral bajo = menos de estos.", "🙈", ROJO)
        ffp = self.ficha("Falso positivo (falsa alarma)", "El modelo dice «sí» y era «no»: bloqueas la tarjeta de alguien inocente. Umbral alto = menos de estos.", "🚨", NARANJA)
        dos_fichas(ffn, ffp)
        with self.voz("Dos nombres para estos errores. Falso negativo: el modelo dice que no, y era que sí. Un fraude que se te escapa."):
            self.play(FadeIn(ffn, shift=UP))
        with self.voz("Falso positivo, o falsa alarma: el modelo dice que sí, y era que no. Como bloquear la tarjeta de alguien inocente. Las métricas para medir todo esto están en el vídeo de evaluación de modelos."):
            self.play(FadeIn(ffp, shift=UP))
        self.limpiar()

        a, b = ventajas(["Entrena rápido", "Coeficientes interpretables", "Da probabilidades, no solo la clase",
                         "Buen modelo de referencia (baseline)", "Va bien si la relación es más o menos lineal"],
                        ["Su frontera de decisión es una recta", "Puede necesitar escalar las variables",
                         "Rinde mal con patrones complejos", "Le afectan las variables irrelevantes y las muy correlacionadas"])
        with self.voz("Ventajas de la regresión logística: entrena rápido, se puede interpretar, y te da probabilidades, no solo un sí o un no. También es un buen baseline."):
            self.play(FadeIn(a, shift=RIGHT * 0.3))
        with self.voz("Limitaciones: su frontera es una recta, puede necesitar escalar las variables, falla con patrones complicados, y le molestan las columnas que no aportan nada o que se repiten."):
            self.play(FadeIn(b, shift=LEFT * 0.3))
        self.limpiar()
        ax, _ = plano((0, 10), (0, 10), w=5.2, h=4.2)
        ax.move_to(LEFT * 3.6 + DOWN * 0.1)
        pa = [(1.5, 7), (2.5, 8.5), (3, 6.2), (1.2, 5.3), (4, 8), (2.2, 4.4), (3.6, 9)]
        pb = [(6.5, 2), (7.5, 3.5), (8.5, 1.5), (6, 4.2), (8, 5), (5.4, 1.2), (9, 3)]
        frontera = Line(ax.c2p(1, 1), ax.c2p(9.5, 9.3), color=AMARILLO, stroke_width=5)
        tf = T("frontera de decisión", 22, color=AMARILLO).next_to(ax, UP, buff=0.15)
        fe = self.ficha("Escalar", "Poner todas las columnas en la misma escala, por ejemplo de 0 a 1. Como pasar todos los precios a la misma moneda.", "📐", AZUL).scale(0.7).move_to(RIGHT * 2.9 + DOWN * 0.1)
        with self.voz("La frontera de decisión es la línea que separa lo que el modelo llama clase cero de lo que llama clase uno. En la logística, siempre es una recta."):
            self.play(Create(ax), FadeIn(puntos(ax, pa, AZUL)), FadeIn(puntos(ax, pb, NARANJA)))
            self.play(Create(frontera), FadeIn(tf))
        with self.voz("Y escalar es poner todas las columnas en la misma escala, por ejemplo de cero a uno. Como pasar todos los precios a euros antes de compararlos. Lo vas a ver muchísimo en los siguientes algoritmos."):
            self.play(FadeIn(fe, shift=LEFT))
        self.limpiar()

        # ================= 6. KNN =================
        self.seccion(6, "KNN: clasificación por vecinos (repaso)")
        pasos = self.lista([("💾", "1. Guarda todos los ejemplos (no entrena)"), ("📏", "2. Busca los k vecinos más cercanos"),
                            ("🗳️", "3. Clasificación: gana la clase más votada"), ("➗", "4. Regresión: hace la media de los vecinos")], size=28, buff=0.32)
        encaja(pasos)
        with self.voz("KNN ya lo viste en el RA uno, y tiene su propio vídeo, así que aquí solo un repaso rápido. Son cuatro ideas."):
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.3) for p in pasos], lag_ratio=0.3), run_time=3)
        with self.voz("Uno: KNN no entrena un modelo, solo guarda todos los datos. Como un alumno que se lleva todos los apuntes al examen. Dos: para un dato nuevo, mide la distancia a todos y coge los k más cercanos."):
            self.play(Indicate(pasos[0]), Indicate(pasos[1]))
        with self.voz("Tres: en clasificación, votan, y gana la clase más repetida. Y cuatro: en regresión, en vez de votar, hace la media. Por ejemplo, el precio medio de los tres pisos más parecidos."):
            self.play(Indicate(pasos[2]), Indicate(pasos[3]))
        self.limpiar()

        ax, etq = plano((0, 10), (0, 10), w=5.6, h=4.6)
        VGroup(ax, etq).move_to(LEFT * 2.6 + DOWN * 0.15)
        azules = [(5.8, 5.9), (6.3, 4.4), (4.3, 6.3), (6.9, 6.3), (5.6, 7.1), (7.4, 5.0), (6.6, 7.6), (7.9, 6.9)]
        rojos = [(2, 2.5), (1.5, 1.4), (3, 1.8), (2.6, 3.4), (1.2, 3.2), (3.5, 2.9), (2.2, 4.5)]
        ruido = (5.25, 4.9)
        da = puntos(ax, azules, AZUL, r=0.1)
        dr = puntos(ax, rojos, ROJO, r=0.1)
        dn = Dot(ax.c2p(*ruido), radius=0.1, color=ROJO)
        nuevo = Star(5, outer_radius=0.2, color=AMARILLO, fill_opacity=1).move_to(ax.c2p(5, 5.3))
        todos = [(p, AZUL) for p in azules] + [(p, ROJO) for p in rojos] + [(ruido, ROJO)]
        orden = sorted(todos, key=lambda t: (t[0][0] - 5) ** 2 + (t[0][1] - 5.3) ** 2)
        with self.voz("Mira este ejemplo. Puntos azules, puntos rojos, y una estrella nueva que queremos clasificar. Pero hay un punto rojo despistado metido entre los azules: es ruido, un dato raro o equivocado."):
            self.play(Create(ax), FadeIn(da), FadeIn(dr))
            self.play(FadeIn(dn, scale=2), FadeIn(nuevo, scale=2))
            self.play(Indicate(dn, color=ROJO, scale_factor=2))
        res_k = None
        circ = None
        for k, v in [(1, "Con k igual a uno, solo mira al vecino más cercano: el rojo despistado. Y dice rojo. Mal: le ha hecho caso al ruido."),
                     (3, "Con k igual a tres, mira tres vecinos: un rojo y dos azules. Gana azul."),
                     (7, "Con k igual a siete, aún más estable. Azul sin dudas.")]:
            rad = np.sqrt((orden[k - 1][0][0] - 5) ** 2 + (orden[k - 1][0][1] - 5.3) ** 2) + 0.25
            nc = Circle(radius=(ax.c2p(rad, 0)[0] - ax.c2p(0, 0)[0]), color=AMARILLO, stroke_width=3).move_to(nuevo)
            na = sum(c == AZUL for _, c in orden[:k])
            nr = k - na
            gana = AZUL if na > nr else ROJO
            nres = VGroup(T(f"k = {k}", 36, color=AMARILLO, weight=BOLD), T(f"azules {na} · rojos {nr}", 26),
                          T("→ " + ("AZUL" if gana == AZUL else "ROJO"), 32, color=gana, weight=BOLD)).arrange(DOWN, buff=0.2).move_to(RIGHT * 4.3 + UP * 0.6)
            with self.voz(v):
                if circ is None:
                    circ, res_k = nc, nres
                    self.play(Create(circ), FadeIn(res_k))
                else:
                    self.play(Transform(circ, nc), Transform(res_k, nres))
                self.play(nuevo.animate.set_color(gana))
        self.limpiar()
        kp = caja("k pequeño", ["Muy sensible al ruido", "Fronteras complicadas e irregulares", "Más riesgo de sobreajuste"], ROJO, ancho=6.0, emoji="🔬")
        kg = caja("k grande", ["Decisiones más suaves y estables", "Puede ignorar detalles locales importantes", "Riesgo de simplificar demasiado"], AZUL, ancho=6.0, emoji="🔭")
        encaja(VGroup(kp, kg).arrange(RIGHT, buff=0.35, aligned_edge=UP), centro=UP * 1.2)
        fso = self.ficha("Sobreajuste (overfitting)", "Memorizar los ejemplos en vez de aprender. Saca un 10 en los ejercicios y suspende el examen.", "🦜", ROJO).scale(0.7).to_edge(DOWN, buff=1.0)
        with self.voz("La diapositiva del profe lo resume. Con k pequeño, el modelo es muy sensible al ruido, hace fronteras retorcidas y se arriesga al sobreajuste."):
            self.play(FadeIn(kp, shift=UP * 0.2))
        with self.voz("Sobreajuste quiere decir memorizar en vez de aprender, como un loro: saca un diez en los ejercicios y suspende el examen."):
            self.play(FadeIn(fso, shift=UP))
        with self.voz("Con k grande, las decisiones son más suaves y estables, pero puede pasar por alto detalles importantes y quedarse demasiado simple."):
            self.play(FadeIn(kg, shift=UP * 0.2))
        self.limpiar()

        tit = T("⚠  Escalado obligatorio", 38, color=AMARILLO, weight=BOLD).move_to(UP * 2.7)
        filas = [("", "edad", "salario"), ("Ana", "25", "30.000 €"), ("Luis", "60", "31.000 €"), ("diferencia", "35", "1.000")]
        tab = VGroup()
        for i, fila in enumerate(filas):
            for j, c in enumerate(fila):
                col = GRIS if i == 0 or j == 0 else (ROJO if i == 3 else WHITE)
                tab.add(T(c, 28, color=col).move_to(RIGHT * (j * 2.6 - 4.5) + UP * (1.6 - i * 0.65)))
        with self.voz("Y lo más importante de KNN: escalar es obligatorio. Mira por qué. Ana tiene veinticinco años y Luis sesenta: se llevan treinta y cinco años, muchísimo. Sus salarios se llevan mil euros, casi nada."):
            self.play(Write(tit))
            self.play(LaggedStart(*[FadeIn(t) for t in tab], lag_ratio=0.05), run_time=2)
        aviso = T("Para la distancia, 1.000 pesa mucho más que 35:\n¡la edad casi no cuenta!", 28, color=ROJO).move_to(DOWN * 1.2)
        with self.voz("Pero al calcular la distancia, el ordenador solo ve números: mil es muchísimo más grande que treinta y cinco. Así que el salario lo domina todo, y la edad casi no cuenta. Al escalar las dos de cero a uno, ya pesan lo justo."):
            self.play(Write(aviso))
            self.play(Indicate(tab[-1], color=ROJO), Indicate(tab[-2], color=ROJO))
        self.limpiar()

        # ================= 7. SVM =================
        self.seccion(7, "SVM: la carretera más ancha")
        ax, _ = plano((0, 10), (0, 10), w=5.4, h=5.0)
        ax.move_to(LEFT * 3.0 + DOWN * 0.1)
        sa = [(4, 6), (6.5, 8.5)]
        sb = [(6, 4), (3.5, 1.5)]
        oa = [(2, 7), (1.5, 4.5), (3, 8.5), (1, 8.8), (4.5, 9.3), (2.4, 5.6), (0.8, 6.4)]
        ob = [(8, 3), (8.5, 5.5), (7, 1.5), (9.2, 2), (5.5, 1.0), (9, 7.2), (7.6, 4.8)]
        dA = puntos(ax, sa + oa, AZUL, r=0.1)
        dB = puntos(ax, sb + ob, NARANJA, r=0.1)
        cands = VGroup(Line(ax.c2p(0.5, 2.2), ax.c2p(9.5, 9.5), color=GRIS, stroke_width=3),
                       Line(ax.c2p(1.2, 0.2), ax.c2p(8.0, 9.8), color=GRIS, stroke_width=3),
                       Line(ax.c2p(0, 0.8), ax.c2p(10, 9.0), color=GRIS, stroke_width=3))
        with self.voz("Siguiente: SVM, que significa máquina de vectores de soporte. Nombre feo, idea bonita. Tenemos dos clases, azules y naranjas. Hay muchas rectas posibles que las separan. ¿Cuál es la mejor?"):
            self.play(Create(ax), FadeIn(dA), FadeIn(dB))
            self.play(LaggedStart(*[Create(c) for c in cands], lag_ratio=0.4), run_time=2)
        w = ValueTracker(0.05)
        calle = always_redraw(lambda: Polygon(ax.c2p(0, w.get_value()), ax.c2p(10 - w.get_value(), 10), ax.c2p(10, 10 - w.get_value()), ax.c2p(w.get_value(), 0),
                                              stroke_width=0, fill_color=AMARILLO, fill_opacity=0.15))
        bordes = always_redraw(lambda: VGroup(DashedLine(ax.c2p(0, w.get_value()), ax.c2p(10 - w.get_value(), 10), color=AMARILLO),
                                               DashedLine(ax.c2p(w.get_value(), 0), ax.c2p(10, 10 - w.get_value()), color=AMARILLO)))
        centro = Line(ax.c2p(0, 0), ax.c2p(10, 10), color=AMARILLO, stroke_width=5)
        with self.voz("SVM escoge la recta que deja la carretera más ancha posible entre los dos grupos. Imagina que construyes una carretera entre dos pueblos y quieres que sea lo más ancha posible sin tirar ninguna casa."):
            self.play(FadeOut(cands), Create(centro))
            self.add(calle, bordes, dA, dB)
            self.play(w.animate.set_value(2), run_time=3)
        sv = VGroup(*[Circle(radius=0.22, color=WHITE, stroke_width=4).move_to(ax.c2p(*p)) for p in sa + sb])
        tsv = caja("Vectores de soporte", ["Los puntos que tocan el borde de la carretera. Ellos deciden dónde va la frontera: dan nombre al algoritmo."], WHITE, ancho=5.4, wrap=30).move_to(RIGHT * 3.6 + UP * 0.2)
        with self.voz("Esa anchura se llama margen, y SVM busca el margen máximo. Y fíjate en estos puntos que tocan el borde: son los vectores de soporte. Son las casas que deciden por dónde pasa la carretera. Si quitas otros puntos, no cambia nada; si mueves estos, sí."):
            self.play(LaggedStart(*[Create(s) for s in sv], lag_ratio=0.2))
            self.play(FadeIn(tsv, shift=LEFT))
        self.limpiar()
        fhp = self.ficha("Hiperplano", "La palabra fina para «frontera». Con 2 variables es una recta; con 3, un plano; con más, un hiperplano.", "📄", AMARILLO)
        fk = self.ficha("Kernel", "Un truco que transforma los datos para que se puedan separar con una frontera sencilla.", "🪄", MORADO)
        dos_fichas(fhp, fk)
        with self.voz("En las diapositivas sale la palabra hiperplano. Es solo la frontera. Con dos columnas es una recta, con tres es un plano, como una hoja de papel, y con más se llama hiperplano."):
            self.play(FadeIn(fhp, shift=UP))
        with self.voz("¿Y si los datos no se pueden separar con una recta? Entonces SVM usa un kernel: un truco que transforma los datos para que sí se puedan separar."):
            self.play(FadeIn(fk, shift=UP))
        self.limpiar()

        xr = [-0.9, -0.45, 0, 0.4, 0.85]
        xb = [-2.6, -2.1, -1.6, 1.6, 2.1, 2.6]
        nl = NumberLine(x_range=[-3, 3, 1], length=8, color=GRIS).move_to(DOWN * 1.6)
        pr = VGroup(*[Dot(nl.n2p(x), radius=0.12, color=ROJO) for x in xr])
        pbz = VGroup(*[Dot(nl.n2p(x), radius=0.12, color=AZUL) for x in xb])
        tq = T("¿Un solo corte que separe rojos y azules? Imposible", 28, color=ROJO).move_to(UP * 2.6)
        with self.voz("Mira este caso: los rojos en el centro y los azules a los lados, todos sobre una línea. No hay ningún corte único que los separe."):
            self.play(Create(nl), FadeIn(pr), FadeIn(pbz))
            self.play(Write(tq))
        ax2 = Axes(x_range=[-3, 3, 1], y_range=[0, 7, 1], x_length=8, y_length=3.8, tips=False, axis_config={"color": GRIS})
        ax2.move_to(DOWN * 0.1)
        t2 = T("Kernel: subimos cada punto según x² y ya se separan con una recta", 26, color=VERDE).move_to(UP * 2.6)
        sep = DashedLine(ax2.c2p(-3, 1.8), ax2.c2p(3, 1.8), color=AMARILLO, stroke_width=5)
        with self.voz("El kernel los sube a otra dimensión: cada punto sube según su valor al cuadrado. Los del centro se quedan abajo y los de los lados suben mucho. ¡Y ahora una recta horizontal los separa!"):
            self.play(Transform(tq, t2), FadeOut(nl), Create(ax2))
            self.play(*[d.animate.move_to(ax2.c2p(x, x * x)) for d, x in zip(pr, xr)], *[d.animate.move_to(ax2.c2p(x, x * x)) for d, x in zip(pbz, xb)], run_time=2.5)
            self.play(Create(sep))
        self.limpiar()

        paneles = VGroup()
        rng2 = np.random.default_rng(3)
        for nombre, desc, col in [("Lineal", "frontera recta", AZUL), ("Polinómico", "curvas", NARANJA), ("RBF (gaussiano)", "el más usado: muy flexible", MORADO)]:
            axp = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=3.6, y_length=3.4, tips=False, axis_config={"color": "#334155", "stroke_width": 1})
            ptsr, ptsb = [], []
            for _ in range(60):
                x, y = rng2.uniform(-2.8, 2.8, 2)
                if nombre == "Lineal":
                    s = y - 0.6 * x
                elif nombre == "Polinómico":
                    s = y - (0.45 * x * x - 1.5)
                else:
                    s = 1.6 - np.hypot(x, y)
                if abs(s) < 0.3:
                    continue
                (ptsr if s > 0 else ptsb).append((x, y))
            dots = VGroup(*[Dot(axp.c2p(*p), radius=0.05, color=ROJO) for p in ptsr], *[Dot(axp.c2p(*p), radius=0.05, color=AZUL) for p in ptsb])
            if nombre == "Lineal":
                fr = axp.plot(lambda x: 0.6 * x, x_range=[-3, 3], color=AMARILLO, stroke_width=4)
            elif nombre == "Polinómico":
                fr = axp.plot(lambda x: 0.45 * x * x - 1.5, x_range=[-3, 3], color=AMARILLO, stroke_width=4)
            else:
                fr = Circle(radius=axp.c2p(1.6, 0)[0] - axp.c2p(0, 0)[0], color=AMARILLO, stroke_width=4).move_to(axp.c2p(0, 0))
            caja_p = SurroundingRectangle(axp, color=col, buff=0.1, corner_radius=0.15)
            tt = VGroup(T(nombre, 28, color=col, weight=BOLD), T(desc, 20, color=GRIS)).arrange(DOWN, buff=0.1).next_to(caja_p, UP, buff=0.15)
            paneles.add(VGroup(caja_p, dots, fr, tt))
        paneles.arrange(RIGHT, buff=0.35)
        encaja(paneles, centro=UP * 0.4)
        voces = ["Los tres kernels del profe. El lineal: frontera recta, para datos que ya se separan con una línea.",
                 "El polinómico: fronteras con curvas, más flexibles.",
                 "Y el RBF, o gaussiano: el más usado. Puede dibujar fronteras muy complicadas, como este círculo que rodea a los rojos."]
        for p, v in zip(paneles, voces):
            with self.voz(v):
                self.play(Create(p[0]), FadeIn(p[3]), FadeIn(p[1]))
                self.play(Create(p[2]), run_time=1.5)
        self.limpiar()
        cards = VGroup(caja("Potente con datasets medianos", ["Va bien con una cantidad moderada de filas y muchas columnas."], VERDE, ancho=6.1, wrap=38),
                       caja("Necesita escalado", ["Las distancias son clave: sin escalar, el margen se deforma."], AMARILLO, ancho=6.1, wrap=38),
                       caja("Lento con datos grandes", ["Con muchísimas filas, tarda una eternidad en entrenar."], ROJO, ancho=6.1, wrap=38),
                       caja("Parámetros difíciles", ["C, gamma y el tipo de kernel hay que buscarlos con cuidado."], ROJO, ancho=6.1, wrap=38))
        cards.arrange_in_grid(2, 2, buff=0.3)
        encaja(cards)
        with self.voz("Ventajas y limitaciones de SVM. Es potente con datasets medianos, con muchas columnas. Pero necesita escalado, igual que KNN, porque trabaja con distancias."):
            self.play(FadeIn(cards[0], shift=UP * 0.2))
            self.play(FadeIn(cards[1], shift=UP * 0.2))
        with self.voz("Es lento con datos muy grandes, y sus hiperparámetros son difíciles de ajustar."):
            self.play(FadeIn(cards[2], shift=UP * 0.2))
            self.play(FadeIn(cards[3], shift=UP * 0.2))
        self.limpiar()
        fC = self.ficha("C", "Lo estricto que es con los errores. C alto: no perdona ningún punto mal puesto. C bajo: permite algunos a cambio de una carretera más ancha.", "👮", AZUL)
        fg = self.ficha("gamma", "En RBF, hasta dónde llega la influencia de cada punto. Gamma alto: fronteras muy retorcidas, peligro de memorizar.", "📡", MORADO)
        dos_fichas(fC, fg)
        with self.voz("C es lo estricto que es con los errores. Con C alto no perdona ni un punto mal colocado. Con C bajo, permite alguno a cambio de una carretera más ancha."):
            self.play(FadeIn(fC, shift=UP))
        with self.voz("Y gamma, en el kernel RBF, dice hasta dónde llega la influencia de cada punto. Con gamma muy alto, la frontera se retuerce alrededor de cada punto, y acaba memorizando."):
            self.play(FadeIn(fg, shift=UP))
        self.limpiar()

        # ================= 8. NAIVE BAYES =================
        self.seccion(8, "Naive Bayes: el detective de las pistas")
        fby = self.ficha("Teorema de Bayes", "Una regla para actualizar lo que crees cuando aparecen pistas. Como un detective: cada pista sube o baja la sospecha.", "🕵️", AZUL)
        encaja(fby)
        with self.voz("Naive Bayes clasifica calculando probabilidades. Para cada clase, calcula cómo de probable es que el dato sea de esa clase, y se queda con la más alta. Para ello usa el teorema de Bayes."):
            self.wait(0.1)
        with self.voz("El teorema de Bayes es una regla para actualizar lo que crees cuando aparecen pistas. Como un detective: cada pista sube o baja su sospecha."):
            self.play(FadeIn(fby, shift=UP))
        self.limpiar()

        mail = caja("📧 Correo nuevo", ["Asunto: ¡GRATIS! Has ganado un PREMIO"], AZUL, ancho=5.6, size=24, wrap=26)
        mail.move_to(LEFT * 3.5 + UP * 1.8)
        filas = [("palabra", "en spam", "en normales"), ("«gratis»", "40 %", "2 %"), ("«premio»", "30 %", "1 %")]
        tab = VGroup()
        for i, fila in enumerate(filas):
            for j, c in enumerate(fila):
                tab.add(T(c, 26, color=GRIS if i == 0 else [WHITE, ROJO, VERDE][j]).move_to(RIGHT * (1.4 + j * 1.9) + UP * (2.3 - i * 0.6)))
        with self.voz("El ejemplo típico es el spam, como tus correos fraudulentos. Llega este correo: gratis, has ganado un premio."):
            self.play(FadeIn(mail, shift=RIGHT))
        with self.voz("Mirando correos antiguos, el algoritmo ha aprendido que la palabra gratis sale en el cuarenta por ciento de los spam, y solo en el dos por ciento de los normales. Premio: treinta por ciento contra uno."):
            self.play(LaggedStart(*[FadeIn(t) for t in tab], lag_ratio=0.08), run_time=2.5)
        cs = T("Spam:    0,5 × 0,40 × 0,30 = 0,06", 30, color=ROJO).move_to(DOWN * 0.1 + LEFT * 0.5)
        cn = T("Normal:  0,5 × 0,02 × 0,01 = 0,0001", 30, color=VERDE).next_to(cs, DOWN, buff=0.3).align_to(cs, LEFT)
        nota = T("0,5 = antes de leer, mitad y mitad", 20, color=GRIS).next_to(cn, DOWN, buff=0.25).align_to(cs, LEFT)
        with self.voz("Ahora multiplica las pistas. Partimos de mitad y mitad, cero coma cinco. Para spam: cero coma cinco por cero coma cuarenta por cero coma treinta. Cero coma cero seis."):
            self.play(FadeIn(nota), Write(cs), run_time=2)
        with self.voz("Para normal: cero coma cinco por cero coma cero dos por cero coma cero uno. Un número diminuto."):
            self.play(Write(cn), run_time=2)
        ver = VGroup(E("🗑️", 60), T("¡SPAM!", 44, color=ROJO, weight=BOLD)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 4.6 + DOWN * 0.3)
        with self.voz("Spam gana por goleada: seiscientas veces más probable. Al cajón del spam."):
            self.play(FadeIn(ver, scale=1.4), Indicate(cs))
        self.limpiar()
        fna = self.ficha("Naive = ingenuo", "Supone que cada pista es independiente: mira «gratis» y «premio» por separado, como si no tuvieran relación.", "🙈", NARANJA)
        fbw = self.ficha("Bolsa de palabras (bag-of-words)", "Convertir un texto en el recuento de cada palabra, sin importar el orden. Como volcar las palabras en una bolsa.", "👜", AZUL)
        dos_fichas(fna, fbw)
        with self.voz("¿Y por qué se llama naive, que significa ingenuo? Porque supone que las variables son independientes dentro de cada clase: mira cada palabra por separado, como si gratis y premio no tuvieran nada que ver. No es verdad, pero aun así funciona muy bien."):
            self.play(FadeIn(fna, shift=UP))
        with self.voz("Y se lleva genial con la bolsa de palabras: convertir un texto en cuántas veces sale cada palabra, sin importar el orden. Como volcar todas las palabras en una bolsa y contarlas."):
            self.play(FadeIn(fbw, shift=UP))
        self.limpiar()
        cards = VGroup(caja("Muy rápido", ["Entrena y predice casi al instante, incluso con muchas columnas."], VERDE, ancho=6.1, emoji="⚡", wrap=38),
                       caja("Ideal para texto", ["Spam, sentimientos de opiniones, clasificar noticias."], VERDE, ancho=6.1, emoji="📰", wrap=38),
                       caja("Pocos datos", ["Puede ir bien con datasets bastante pequeños."], VERDE, ancho=6.1, emoji="🤏", wrap=38),
                       caja("Supuesto de independencia", ["Si las columnas están muy relacionadas, rinde peor."], ROJO, ancho=6.1, emoji="⚠️", wrap=38))
        cards.arrange_in_grid(2, 2, buff=0.3)
        encaja(cards)
        with self.voz("Resumen de Naive Bayes. Es rapidísimo, es ideal para texto, como el spam, el análisis de sentimientos, que es saber si una opinión es positiva o negativa, o clasificar noticias. Y funciona con pocos datos."):
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards[:3]], lag_ratio=0.4), run_time=3)
        with self.voz("Su punto débil es justo ese supuesto ingenuo: si las variables están muy relacionadas entre sí, rinde peor."):
            self.play(FadeIn(cards[3], shift=UP * 0.2))
        self.limpiar()

        # ================= 9. K-MEANS =================
        self.seccion(9, "K-means: agrupar alrededor de centros")
        fcl = self.ficha("Cluster", "Un grupo de puntos parecidos, que están cerca unos de otros. Como una pandilla de amigos en el patio.", "👥", MORADO)
        fce = self.ficha("Centroide", "El punto central de cada grupo, la media de sus puntos. Como el punto de encuentro de la pandilla.", "📍", AMARILLO)
        dos_fichas(fcl, fce)
        with self.voz("Pasamos al aprendizaje no supervisado, sin respuestas. K-means agrupa los datos en k grupos, llamados clusters. Un cluster es un grupo de puntos parecidos, como una pandilla de amigos en el patio."):
            self.play(FadeIn(fcl, shift=UP))
        with self.voz("Cada grupo tiene un centroide: su punto central, la media de todos sus puntos. Como el punto de encuentro de la pandilla. K-means asigna cada punto al centroide más cercano."):
            self.play(FadeIn(fce, shift=UP))
        self.limpiar()
        req = self.lista([("🚫", "Sin etiquetas: no usa variable objetivo"), ("📏", "Se basa en distancias al centroide"), ("📐", "Escalado obligatorio (como KNN y SVM)")], size=30)
        encaja(req)
        with self.voz("Tres cosas del profe. No usa etiquetas. Se basa en distancias. Y, por eso mismo, hay que escalar las variables: si no, una columna con números grandes manda sobre las demás."):
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in req], lag_ratio=0.4), run_time=3)
        self.limpiar()

        ax, _ = plano((0, 10), (0, 10), w=6.0, h=5.0)
        ax.move_to(LEFT * 2.8 + DOWN * 0.15)
        centros = np.array([[2.5, 7.5], [7.5, 7.0], [5.0, 2.5]])
        P = np.vstack([c + rng.normal(0, 0.9, (12, 2)) for c in centros]).clip(0.3, 9.7)
        pd = VGroup(*[Dot(ax.c2p(*p), radius=0.08, color=WHITE) for p in P])
        cols3 = [ROJO, VERDE, AZUL]
        C0 = [[4.0, 9.0], [5.2, 8.6], [8.5, 1.5]]
        hist = kmeans_pasos(P, C0)
        cx = VGroup(*[cruz(c).move_to(ax.c2p(*p)) for c, p in zip(cols3, C0)])
        panel = VGroup()

        def poner_panel(texto, color=AMARILLO):
            t = VGroup(*[T(l, 26, color=color if i == 0 else WHITE, weight=BOLD if i == 0 else NORMAL) for i, l in enumerate(texto)]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            return t.move_to(RIGHT * 4.0 + UP * 0.8)
        p1 = poner_panel(["Paso 1: inicialización", "Elegir k = 3", "Poner 3 centroides"])
        with self.voz("Vamos a verlo en acción. Tenemos puntos sin etiquetar, todos blancos. Paso uno: elegimos k, el número de grupos. Hay que decidirlo antes de empezar. Ponemos k igual a tres."):
            self.play(Create(ax), LaggedStart(*[FadeIn(d) for d in pd], lag_ratio=0.03), run_time=2)
            self.play(FadeIn(p1))
        with self.voz("Y colocamos tres centroides de partida, las cruces. Pueden ponerse al azar, o con un método más listo que se llama k-means más más, que los reparte separados entre sí. Aquí los pongo mal a propósito."):
            self.play(LaggedStart(*[FadeIn(c, scale=2) for c in cx], lag_ratio=0.3))
        fk2 = T("Una mala inicialización puede dar grupos peores", 22, color=GRIS).next_to(p1, DOWN, buff=0.3)
        self.play(FadeIn(fk2))
        a0 = hist[0][0]
        ej = 5
        lineas = VGroup(*[DashedLine(ax.c2p(*P[ej]), cx[k].get_center(), color=cols3[k], stroke_width=2) for k in range(3)])
        p2 = poner_panel(["Paso 2: asignación", "Cada punto se va con", "el centroide más cercano"])
        with self.voz("Paso dos: asignación. Cada punto mide su distancia a los tres centroides, en línea recta, como con una regla. Eso se llama distancia euclídea. Y se va con el más cercano."):
            self.play(FadeOut(p1), FadeOut(fk2), FadeIn(p2))
            self.play(Create(lineas), Indicate(pd[ej], scale_factor=2))
            self.play(pd[ej].animate.set_color(cols3[a0[ej]]), FadeOut(lineas))
            self.play(*[d.animate.set_color(cols3[a0[i]]) for i, d in enumerate(pd)], run_time=1.5)
        p3 = poner_panel(["Paso 3: actualizar y repetir", "Mover cada centroide al", "centro de su grupo,", "reasignar... y otra vez"])
        voces = ["Paso tres: cada centroide se mueve al centro de su grupo, la media de sus puntos. Y con los centroides nuevos, los puntos se reasignan.",
                 "Y se repite: mover centroides, reasignar puntos.",
                 "Otra vuelta más..."]
        for it in range(len(hist)):
            a, Cv, Cn = hist[it]
            if np.allclose(Cv, Cn, atol=1e-3):
                break
            a_sig = hist[it + 1][0] if it + 1 < len(hist) else a
            v = voces[min(it, len(voces) - 1)]
            with self.voz(v):
                if it == 0:
                    self.play(FadeOut(p2), FadeIn(p3))
                self.play(*[cx[k].animate.move_to(ax.c2p(*Cn[k])) for k in range(3)], run_time=1.5)
                self.play(*[d.animate.set_color(cols3[a_sig[i]]) for i, d in enumerate(pd)], run_time=1)
            if it >= 2:
                break
        fin_k = T("Los centroides ya no se mueven: ¡terminado!", 26, color=VERDE).next_to(p3, DOWN, buff=0.4)
        with self.voz("Se para cuando los centroides apenas se mueven entre una vuelta y la siguiente. Y ya tenemos nuestros tres grupos."):
            self.play(*[cx[k].animate.move_to(ax.c2p(*hist[-1][2][k])) for k in range(3)], run_time=0.8)
            self.play(Write(fin_k))
        self.limpiar()

        ax, etq = plano((0, 8), (0, 100), w=6.4, h=4.4, xl="k (número de grupos)", yl="inercia", paso=(1, 20))
        VGroup(ax, etq).move_to(LEFT * 2.5 + DOWN * 0.1)
        iner = [100, 58, 22, 18, 15, 13, 12, 11]
        nks = VGroup(*[T(str(k), 20, color=GRIS).next_to(ax.c2p(k, 0), DOWN, buff=0.12) for k in range(1, 9)])
        graf = VMobject(color=AZUL, stroke_width=5).set_points_as_corners([ax.c2p(k + 1, v) for k, v in enumerate(iner)])
        gd = VGroup(*[Dot(ax.c2p(k + 1, v), color=AZUL, radius=0.08) for k, v in enumerate(iner)])
        fin = self.ficha("Inercia", "La suma de lo lejos que está cada punto de su centroide. Menos inercia = grupos más apretados.", "📏", AZUL).scale(0.62).move_to(RIGHT * 3.5 + UP * 1.5)
        with self.voz("¿Y cómo elijo k? Con el método del codo. Primero, una palabra: la inercia. Es la suma de lo lejos que está cada punto de su centroide. Cuanto más pequeña, más apretados están los grupos."):
            self.play(FadeIn(fin, shift=LEFT))
        with self.voz("Probamos k igual a uno, dos, tres, y así, y dibujamos la inercia. Siempre baja, porque con más grupos los puntos tienen un centro más cerca."):
            self.play(Create(ax), FadeIn(etq), FadeIn(nks))
            self.play(Create(graf), LaggedStart(*[FadeIn(d) for d in gd], lag_ratio=0.15), run_time=3)
        codo = Circle(radius=0.32, color=AMARILLO, stroke_width=5).move_to(gd[2])
        brazo = VGroup(E("💪", 60), T("¡el codo! k = 3", 28, color=AMARILLO, weight=BOLD)).arrange(RIGHT, buff=0.2).move_to(RIGHT * 3.5 + DOWN * 0.6)
        with self.voz("Pero a partir de cierto punto, casi deja de bajar. La gráfica parece un brazo doblado, y el codo marca el mejor k: el que más ganancia da. Aquí, tres."):
            self.play(Create(codo), FadeIn(brazo, shift=LEFT))
        dom = T("También ayuda conocer el problema: tallas S, M y L → k = 3", 22, color=GRIS).move_to(RIGHT * 3.4 + DOWN * 1.6)
        if dom.width > 6:
            dom.scale_to_fit_width(6)
        with self.voz("Y también ayuda conocer el problema. Si agrupas camisetas por tallas y vendes la S, la M y la L, ya sabes que buscas tres grupos. Hay otra métrica, Silhouette, que verás en el tema de métricas."):
            self.play(FadeIn(dom))
        self.limpiar()

        # anillos: K-means falla
        rngA = np.random.default_rng(11)
        ang1 = rngA.uniform(0, 2 * PI, 22)
        ang2 = rngA.uniform(0, 2 * PI, 40)
        inner = np.c_[0.9 * np.cos(ang1), 0.9 * np.sin(ang1)] + rngA.normal(0, 0.12, (22, 2))
        outer = np.c_[2.3 * np.cos(ang2), 2.3 * np.sin(ang2)] + rngA.normal(0, 0.12, (40, 2))
        PP = np.vstack([inner, outer])
        hk = kmeans_pasos(PP, [[-1.5, 0], [1.5, 0]], iters=20)
        ak = hk[-1][0]
        def anillo(asig, colores, pos, titulo, tc):
            g = VGroup(*[Dot(pos + 0.75 * np.array([p[0], p[1], 0]), radius=0.06, color=colores[asig[i]]) for i, p in enumerate(PP)])
            t = T(titulo, 26, color=tc, weight=BOLD).next_to(g, UP, buff=0.3)
            return VGroup(g, t)
        izqA = anillo(ak, [ROJO, AZUL], LEFT * 3.3 + DOWN * 0.3, "Lo que hace K-means ✖", ROJO)
        derA = anillo([0] * 22 + [1] * 40, [AMARILLO, MORADO], RIGHT * 3.3 + DOWN * 0.3, "Lo que querríamos ✔", VERDE)
        with self.voz("Limitaciones de K-means. La más famosa: asume grupos redondos, como bolas. Si los datos forman un anillo alrededor de otro grupo, K-means los corta por la mitad, como una pizza."):
            self.play(FadeIn(izqA[0]))
            self.play(Write(izqA[1]))
        with self.voz("Lo correcto sería el anillo por un lado y el centro por otro. Pero K-means solo sabe medir distancia a un centro, y no ve formas."):
            self.play(FadeIn(derA))
        self.limpiar()
        rngO = np.random.default_rng(5)
        G = np.array([0.0, 0.0]) + rngO.normal(0, 0.45, (12, 2))
        base_pts = VGroup(*[Dot(np.array([p[0] - 2, p[1] - 0.2, 0]), radius=0.08, color=AZUL) for p in G])
        cm = G.mean(0)
        cc = cruz(AMARILLO).move_to(np.array([cm[0] - 2, cm[1] - 0.2, 0]))
        outlier = Dot(np.array([4.5, -0.2 + 0.3, 0]), radius=0.12, color=ROJO)
        G2 = np.vstack([G, [[6.5, 0.3]]])
        cm2 = G2.mean(0)
        tout = T("outlier", 24, color=ROJO).next_to(outlier, UP, buff=0.15)
        with self.voz("Los outliers también le hacen daño. Este grupo tiene su centroide en medio. Pero si aparece un punto rarísimo muy lejos, como el centroide es una media, el punto raro lo arrastra hacia fuera."):
            self.play(FadeIn(base_pts), FadeIn(cc))
            self.play(FadeIn(outlier, scale=2), FadeIn(tout))
            self.play(cc.animate.move_to(np.array([cm2[0] - 2, cm2[1] - 0.2, 0])), run_time=1.5)
        self.limpiar()
        lim = [("⭕", "Formas irregulares", "anillos, lunas: no las ve"), ("🌫️", "Densidades distintas", "un grupo apretado y otro disperso"),
               ("🐘", "Tamaños muy distintos", "el grande se come al pequeño"), ("🦄", "Outliers", "arrastran el centroide"),
               ("📐", "Sin escalar", "las distancias salen mal"), ("❓", "k incorrecto", "los grupos no significan nada")]
        cards = VGroup(*[caja(t, [d], ROJO, ancho=4.0, size=20, tsize=24, emoji=e, wrap=24) for e, t, d in lim])
        cards.arrange_in_grid(2, 3, buff=0.25)
        tt = T("K-means va mejor con grupos compactos, redondos y de tamaño parecido", 24, color=VERDE)
        encaja(VGroup(cards, tt).arrange(DOWN, buff=0.35))
        with self.voz("La lista completa del profe. Formas irregulares. Grupos con densidades distintas, uno muy apretado y otro muy disperso. Tamaños muy distintos, porque un grupo grande se come puntos del pequeño."):
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards[:3]], lag_ratio=0.3), run_time=2.5)
        with self.voz("Los outliers, no escalar, y escoger un k que no tiene que ver con los datos. En resumen: K-means va mejor con grupos compactos, redondos y de tamaño parecido."):
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards[3:]], lag_ratio=0.3), run_time=2.5)
            self.play(Write(tt))
        self.limpiar()

        # ================= 10. DBSCAN y PCA =================
        self.seccion(10, "DBSCAN y PCA")
        fde = self.ficha("Densidad", "Cuántos puntos hay apretados en una zona. Como la gente en un concierto: delante hay mucha densidad; al fondo, poca.", "🎤", AZUL)
        encaja(fde)
        with self.voz("DBSCAN es otra forma de agrupar, pero en vez de buscar centros, busca zonas densas. Densidad es cuántos puntos hay apretados en un sitio. Como en un concierto: delante del escenario hay mucha gente junta; al fondo, gente suelta."):
            self.play(FadeIn(fde, shift=UP))
        self.limpiar()
        rngN = np.random.default_rng(2)
        ruido_p = np.array([[2.9, 2.4], [-3.0, 2.2], [3.1, -2.3], [-2.8, -2.6], [0.2, 3.1]])
        PD = np.vstack([PP, ruido_p])
        esc = 0.85
        org = LEFT * 2.3 + DOWN * 0.15
        pts = VGroup(*[Dot(org + esc * np.array([p[0], p[1], 0]), radius=0.07, color=WHITE) for p in PD])
        with self.voz("Volvemos a los anillos que K-means no sabía separar, y añado unos cuantos puntos sueltos."):
            self.play(LaggedStart(*[FadeIn(d) for d in pts], lag_ratio=0.02), run_time=2)
        ip = 30
        eps_r = 0.75
        circ = Circle(radius=eps_r, color=AMARILLO, stroke_width=3).move_to(pts[ip])
        panel = VGroup(T("eps = el radio del círculo", 26, color=AMARILLO), T("(el «largo del brazo»)", 22, color=GRIS),
                       T("min_samples = vecinos mínimos", 26, color=NARANJA), T("para ser zona densa", 22, color=GRIS)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(RIGHT * 4.0 + UP * 1.4)
        vecinos = [i for i, p in enumerate(PD) if np.hypot(*(p - PD[ip])) * esc <= eps_r and i != ip]
        with self.voz("DBSCAN tiene dos hiperparámetros. Eps es el radio de un círculo alrededor de cada punto, como el largo de tu brazo. Y min samples, el número mínimo de vecinos dentro de ese círculo para considerar que es una zona densa."):
            self.play(Create(circ), FadeIn(panel))
            self.play(*[Indicate(pts[i], color=AMARILLO, scale_factor=2) for i in vecinos])
        with self.voz("Si dentro de tu brazo tienes suficientes vecinos, estás en una zona densa. Y el grupo se va extendiendo de vecino en vecino, como un rumor que pasa de persona a persona."):
            orden_o = sorted(range(22, 62), key=lambda i: np.arctan2(PD[i][1], PD[i][0]))
            self.play(LaggedStart(*[pts[i].animate.set_color(MORADO) for i in orden_o], lag_ratio=0.05), circ.animate.set_opacity(0), run_time=3)
            self.play(LaggedStart(*[pts[i].animate.set_color(AMARILLO) for i in range(22)], lag_ratio=0.05), run_time=1.5)
        xs_r = VGroup(*[cruz(GRIS, 0.13).move_to(pts[i]) for i in range(62, 67)])
        trz = VGroup(T("Resultado: 2 grupos (los ha contado él solo)", 24, color=VERDE), T("+ 5 puntos de ruido ✖", 24, color=GRIS)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(RIGHT * 4.0 + DOWN * 0.8)
        with self.voz("Los puntos sueltos, que no tienen vecinos cerca, no se meten en ningún grupo: DBSCAN los marca como ruido. Y fíjate: ha descubierto él solo que hay dos grupos, sin decirle k, y con formas raras."):
            self.play(*[pts[i].animate.set_color(GRIS) for i in range(62, 67)], FadeIn(xs_r))
            self.play(FadeIn(trz, shift=UP * 0.2))
        self.limpiar()
        cards = VGroup(caja("✔ Descubre el número de clusters", [], VERDE, ancho=6.2, tsize=24),
                       caja("✔ Detecta formas irregulares", [], VERDE, ancho=6.2, tsize=24),
                       caja("✔ Marca los puntos aislados como ruido", [], VERDE, ancho=6.2, tsize=24),
                       caja("⚙ eps y min_samples controlan la densidad", [], AMARILLO, ancho=6.2, tsize=24))
        cards.arrange(DOWN, buff=0.25)
        encaja(cards)
        with self.voz("Las cuatro ideas de DBSCAN que pone el profe: descubre solo el número de grupos, encuentra formas irregulares, marca los puntos aislados como ruido, y se controla con eps y min samples."):
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in cards], lag_ratio=0.35), run_time=3.5)
        self.limpiar()

        # PCA
        fdi = self.ficha("Dimensión", "Cada columna (variable) de tu tabla. 3 columnas = 3 dimensiones. Tu práctica de compras tenía más de 15.", "🧊", AZUL)
        fpca = self.ficha("PCA (reducción dimensional)", "Resumir muchas columnas en pocas nuevas, perdiendo la menor información posible.", "🗜️", MORADO)
        dos_fichas(fdi, fpca)
        with self.voz("Y ahora PCA, que no agrupa: reduce dimensiones. Una dimensión es cada columna de tu tabla. Tres columnas, tres dimensiones. Tu práctica de la tienda online tenía más de quince."):
            self.play(FadeIn(fdi, shift=UP))
        with self.voz("PCA resume muchas columnas en unas pocas columnas nuevas, perdiendo la menor información posible."):
            self.play(FadeIn(fpca, shift=UP))
        self.limpiar()
        bici = VGroup(E("🚲", 150), T("Foto de lado: ¡una bici!", 26, color=VERDE)).arrange(DOWN, buff=0.3).move_to(LEFT * 3.3 + UP * 0.3)
        frente = VGroup(RoundedRectangle(corner_radius=0.05, width=0.18, height=1.5, fill_color=GRIS, fill_opacity=1, stroke_width=0),
                        Line(LEFT * 0.5, RIGHT * 0.5, color=GRIS, stroke_width=6).shift(UP * 0.55))
        frente_g = VGroup(frente, T("Foto de frente: ¿esto qué es?", 26, color=ROJO)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.3 + UP * 0.3)
        with self.voz("Es como hacer una foto en dos dimensiones de un objeto en tres dimensiones. Si fotografías una bici de lado, se reconoce perfectamente: casi no pierdes información."):
            self.play(FadeIn(bici, scale=0.7))
        with self.voz("Si la fotografías de frente, solo ves una rayita. Has perdido casi todo. PCA busca automáticamente el mejor ángulo para la foto: el que conserva más información."):
            self.play(FadeIn(frente_g, scale=0.7))
        self.limpiar()
        rngP = np.random.default_rng(4)
        tpar = rngP.normal(0, 1.4, 30)
        dirv = np.array([np.cos(0.5), np.sin(0.5)])
        perp = np.array([-dirv[1], dirv[0]])
        PC = np.array([t * dirv + rngP.normal(0, 0.3) * perp for t in tpar])
        org = LEFT * 2.6 + DOWN * 0.2
        pp = VGroup(*[Dot(org + np.array([p[0], p[1], 0]), radius=0.07, color=AZUL) for p in PC])
        eje = Line(org - 3.3 * np.array([*dirv, 0]), org + 3.3 * np.array([*dirv, 0]), color=AMARILLO, stroke_width=5)
        teje = T("componente 1", 24, color=AMARILLO).next_to(eje.get_end(), UP, buff=0.1)
        info = VGroup(T("2 columnas", 30), T("↓", 36, color=AMARILLO), T("1 componente", 30, color=AMARILLO, weight=BOLD)).arrange(DOWN, buff=0.2).move_to(RIGHT * 4.3 + UP * 0.5)
        with self.voz("Mira cómo lo hace. Aquí hay datos con dos columnas. Están estirados en diagonal. PCA busca la dirección en la que los datos están más repartidos, donde hay más variabilidad. Esa dirección es el componente uno."):
            self.play(LaggedStart(*[FadeIn(p) for p in pp], lag_ratio=0.03), run_time=1.5)
            self.play(Create(eje), FadeIn(teje))
        with self.voz("Luego aplasta cada punto sobre esa línea. Ahora con un solo número por punto los tenemos casi tan bien descritos como con dos."):
            self.play(*[p.animate.move_to(org + float(np.dot(q, dirv)) * np.array([*dirv, 0])) for p, q in zip(pp, PC)], run_time=2)
            self.play(FadeIn(info, shift=LEFT))
        self.limpiar()
        cards = VGroup(caja("Concentra la variabilidad", ["Los componentes guardan la mayor parte de la información."], VERDE, ancho=6.2, emoji="🎯", wrap=40),
                       caja("Visualizar y acelerar", ["Permite dibujar datos en 2D o 3D y entrena más rápido."], VERDE, ancho=6.2, emoji="🚀", wrap=40),
                       caja("Difícil de interpretar", ["Un componente es una mezcla de columnas: ya no es «edad» ni «precio»."], ROJO, ancho=6.2, emoji="🌀", wrap=40))
        cards.arrange(DOWN, buff=0.25)
        encaja(cards)
        with self.voz("Lo que dice el profe de PCA: crea componentes que concentran la mayor variabilidad. Sirve para dibujar datos de muchas columnas en una gráfica de dos o tres dimensiones, y para que el entrenamiento vaya más rápido."):
            self.play(FadeIn(cards[0], shift=RIGHT * 0.3))
            self.play(FadeIn(cards[1], shift=RIGHT * 0.3))
        with self.voz("El problema: cada componente es una mezcla de varias columnas, así que ya no significa algo claro como la edad o el precio. Es difícil de interpretar."):
            self.play(FadeIn(cards[2], shift=RIGHT * 0.3))
        self.limpiar()

        # K-means vs DBSCAN
        filas = [("", "K-means", "DBSCAN"), ("¿Necesita nº de clusters?", "Sí (k)", "No"), ("¿Usa centroides?", "Sí", "No"),
                 ("¿Detecta ruido?", "No directamente", "Sí"), ("¿Formas irregulares?", "Limitado", "Sí"),
                 ("Parámetros", "k", "eps, min_samples"), ("¿Sensible al escalado?", "Sí", "Sí")]
        tabla = VGroup()
        for i, f in enumerate(filas):
            fila = VGroup()
            for j, c in enumerate(f):
                color = AMARILLO if i == 0 else (GRIS if j == 0 else WHITE)
                t = T(c, 26 if i else 30, color=color, weight=BOLD if i == 0 else NORMAL)
                t.move_to(RIGHT * [-3.4, 1.0, 4.4][j] + UP * (2.5 - i * 0.68))
                fila.add(t)
            tabla.add(fila)
        sep = VGroup(*[Line(LEFT * 6.3, RIGHT * 6.3, color="#334155").move_to(UP * (2.5 - i * 0.68 - 0.34)) for i in range(6)])
        with self.voz("Para cerrar, la tabla del profe que compara K-means y DBSCAN. K-means necesita que le digas k; DBSCAN no. K-means usa centroides; DBSCAN no."):
            self.play(FadeIn(tabla[0]), Create(sep))
            self.play(LaggedStart(*[FadeIn(f) for f in tabla[1:3]], lag_ratio=0.4))
        with self.voz("DBSCAN detecta el ruido y las formas raras; K-means, no. Sus parámetros: k, contra eps y min samples. Y ojo: los dos son sensibles al escalado, porque los dos usan distancias."):
            self.play(LaggedStart(*[FadeIn(f) for f in tabla[3:]], lag_ratio=0.4), run_time=2.5)
        frase = T("K-means busca centros; DBSCAN busca regiones densas.", 30, color=VERDE, weight=BOLD).move_to(DOWN * 2.2)
        with self.voz("En una frase: K-means busca centros; DBSCAN busca regiones densas."):
            self.play(Write(frase))
        self.limpiar()

        # ================= RESUMEN POR FAMILIAS =================
        fams = [("Modelos lineales", "Regresión lineal, regresión logística. Simples, rápidos e interpretables. Buen punto de partida.", AZUL, "📏"),
                ("Sensibles a la geometría y la escala", "KNN, K-means, SVM. Usan distancias: ¡escala siempre!", NARANJA, "📐"),
                ("Basados en árboles", "Árbol, Random Forest, Gradient Boosting, XGBoost. Curvas sin escalar. (Otro vídeo)", VERDE, "🌳"),
                ("No supervisados", "K-means, DBSCAN, PCA. Explorar datos sin etiquetas, agrupar o reducir columnas.", MORADO, "🧩")]
        cards = VGroup(*[caja(t, [d], c, ancho=6.2, size=21, tsize=26, emoji=e, wrap=40) for t, d, c, e in fams])
        cards.arrange_in_grid(2, 2, buff=0.3)
        tit = T("El mapa, por familias", 36, color=AMARILLO, weight=BOLD)
        encaja(VGroup(tit, cards).arrange(DOWN, buff=0.35))
        with self.voz("El profe termina agrupando todo en cuatro familias. Los modelos lineales: regresión lineal y logística. Simples, rápidos y fáciles de explicar. Siempre son un buen punto de partida."):
            self.play(Write(tit), FadeIn(cards[0], shift=UP * 0.2))
        with self.voz("Los sensibles a la geometría y la escala: KNN, K-means y SVM. Trabajan con distancias, así que hay que escalar siempre."):
            self.play(FadeIn(cards[1], shift=UP * 0.2))
        with self.voz("Los basados en árboles: el árbol de decisión, Random Forest, Gradient Boosting y XGBoost. Pillan relaciones curvas y no necesitan escalar. Esos, en su propio vídeo."):
            self.play(FadeIn(cards[2], shift=UP * 0.2))
        with self.voz("Y los no supervisados: K-means, DBSCAN y PCA, para explorar datos sin etiquetas, encontrar grupos o reducir columnas."):
            self.play(FadeIn(cards[3], shift=UP * 0.2))
        self.limpiar()
        sig = self.lista([("📊", "Métricas: accuracy, precision, recall, F1, MAE, MSE, RMSE, matriz de confusión"),
                          ("⚖️", "Generalización: sesgo y varianza, validación cruzada, Grid Search"),
                          ("🏆", "Selección de modelos: curvas ROC y cómo elegir el modelo final")], size=24, buff=0.4)
        tsig = T("Siguiente bloque: evaluar modelos", 34, color=AMARILLO, weight=BOLD)
        encaja(VGroup(tsig, sig).arrange(DOWN, buff=0.45))
        with self.voz("Y lo que viene después, que está en el vídeo de evaluación: cómo medir si un modelo es bueno, cómo saber si generaliza, y cómo elegir el modelo final. Justo lo de tu práctica del fraude y las viviendas."):
            self.play(Write(tsig))
            self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.3) for s in sig], lag_ratio=0.4), run_time=3)
        self.limpiar()

        tit, filas = self.resumen([
            "Algoritmo = la receta · Modelo = el pastel (lo que predice)",
            "Parámetros los aprende solo · hiperparámetros los eliges tú",
            "¿Hay respuesta? No → no supervisado · Sí: número → regresión, categoría → clasificación",
            "Regresión lineal: ŷ = b₀ + b₁·x  (50.000 + 1.800 × 80 = 194.000 €)",
            "Regresión logística: sigmoide → probabilidad → umbral (0,5 / 0,3 / 0,7)",
            "KNN: votan los k vecinos · SVM: carretera más ancha + kernels",
            "Naive Bayes: multiplica pistas, ideal para spam y texto",
            "K-means: elegir k, asignar, mover centroides, repetir · codo para k",
            "DBSCAN: zonas densas + ruido · PCA: la mejor foto con menos columnas",
            "KNN, SVM, K-means y DBSCAN usan distancias: ¡escala siempre!",
        ])
        with self.voz("Resumen de lo que tienes que saber. El algoritmo es la receta y el modelo es el pastel. Los parámetros los aprende solo; los hiperparámetros los eliges tú. Y para escoger: ¿hay respuesta, y es un número o una categoría?"):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:3]], lag_ratio=0.4))
        with self.voz("La regresión lineal dibuja la mejor recta. La logística da una probabilidad y decide con un umbral."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[3:5]], lag_ratio=0.4))
        with self.voz("KNN pregunta a los vecinos, SVM busca la carretera más ancha, y Naive Bayes multiplica pistas como un detective."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[5:7]], lag_ratio=0.4))
        with self.voz("K-means agrupa alrededor de centros, DBSCAN busca zonas densas, y PCA hace la mejor foto con menos columnas. Y todo lo que mide distancias necesita escalar."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[7:]], lag_ratio=0.4))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("🗺️", 120), T("¡Ya tienes el mapa de los algoritmos!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Ya tienes el mapa entero. Cuando te pidan escoger un algoritmo en una práctica, vuelve a este mapa. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
