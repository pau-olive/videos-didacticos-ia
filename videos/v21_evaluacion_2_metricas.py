from base import *

# ---------------------------------------------------------------------------
# Datos del ejercicio 1 (fraude): (nombre, ¿fraude real?, probabilidad del modelo)
TRANS = [("T1", 1, .95), ("T2", 0, .82), ("T3", 1, .76), ("T4", 0, .68), ("T5", 1, .58), ("T6", 0, .54),
         ("T7", 0, .46), ("T8", 1, .41), ("T9", 0, .35), ("T10", 1, .27), ("T11", 0, .19), ("T12", 0, .08)]
X0, LARGO = -4.6, 10.8          # recta de probabilidades: x de 0 a 1
Y_LINEA, Y_SI, Y_NO = 1.95, 2.5, 1.3
CX, CY, CW, CH = [-2.65, 0.45], [-0.25, -1.3], 3.0, 1.0   # matriz de confusión pequeña
ETIQ = {(0, 0): ("TP", "fraude cazado", VERDE), (0, 1): ("FN", "fraude que se escapa", ROJO),
        (1, 0): ("FP", "falsa alarma", NARANJA), (1, 1): ("TN", "normal bien dejado", VERDE)}


def xp(p):
    return X0 + p * LARGO


def ficha_t(nombre, fraude, r=0.22):
    c = Circle(radius=r, stroke_color=WHITE, stroke_width=2, fill_color=ROJO if fraude else AZUL, fill_opacity=1)
    t = T(nombre, 15 if len(nombre) < 3 else 12, color=BLACK, weight=BOLD).move_to(c)
    return VGroup(c, t)


def casilla(fraude, p, u):
    return (0 if fraude else 1, 0 if p >= u else 1)


def posiciones(u):
    grupos = {}
    for i, (n, f, p) in enumerate(TRANS):
        grupos.setdefault(casilla(f, p, u), []).append(i)
    pos = [None] * 12
    for (r, c), idx in grupos.items():
        k = len(idx)
        for j, i in enumerate(idx):
            pos[i] = np.array([CX[c] + (j - (k - 1) / 2) * 0.46, CY[r] - 0.13, 0])
    return pos


def cuentas(u):
    n = {k: 0 for k in ETIQ}
    for _, f, p in TRANS:
        n[casilla(f, p, u)] += 1
    return n


def etiqueta(clave, n=None, size=17):
    k, txt, col = ETIQ[clave]
    s = f"{k} · {txt}" if n is None else f"{k} = {n} · {txt}"
    return T(s, size, color=col, weight=BOLD).move_to([CX[clave[1]], CY[clave[0]] + 0.3, 0])


def tabla(filas, anchos, size=24, alto=0.5, colores=None):
    """Tabla sencilla: filas = listas de textos. Devuelve VGroup de filas (cada fila VGroup de celdas)."""
    g = VGroup()
    for i, fila in enumerate(filas):
        f = VGroup()
        x = 0
        for j, (txt, w) in enumerate(zip(fila, anchos)):
            col = WHITE if colores is None else colores[i][j]
            t = T(txt, size, color=col, weight=BOLD if i == 0 else NORMAL)
            if t.width > w - 0.1:
                t.scale_to_fit_width(w - 0.1)
            t.move_to([x + w / 2, -i * alto, 0])
            f.add(t)
            x += w
        g.add(f)
    return g.move_to(ORIGIN)


def codigo(lineas, size=24):
    filas = VGroup(*[Text(l if l else " ", font=MONO, font_size=size, color="#e2e8f0") for l in lineas])
    filas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    caja = RoundedRectangle(corner_radius=0.2, width=filas.width + 0.6, height=filas.height + 0.5,
                            fill_color="#020617", fill_opacity=1, stroke_color=GRIS, stroke_width=1.5).move_to(filas)
    return VGroup(caja, filas)


def caja(mob, color=AZUL, buff=0.3):
    r = RoundedRectangle(corner_radius=0.25, width=mob.width + 2 * buff, height=mob.height + 2 * buff,
                         stroke_color=color, fill_color="#1e293b", fill_opacity=1).move_to(mob)
    return VGroup(r, mob)


def ejes(xr, yr, xl, yl, xlab, ylab, ticks_x, ticks_y, pos):
    ax = Axes(x_range=xr, y_range=yr, x_length=xl, y_length=yl, tips=False, axis_config={"color": GRIS}).move_to(pos)
    nums = VGroup()
    for v, s in ticks_x:
        nums.add(T(s, 16, color=GRIS).next_to(ax.c2p(v, yr[0]), DOWN, buff=0.1))
    for v, s in ticks_y:
        nums.add(T(s, 16, color=GRIS).next_to(ax.c2p(xr[0], v), LEFT, buff=0.1))
    lx = T(xlab, 20, color=GRIS).next_to(ax, DOWN, buff=0.4)
    ly = T(ylab, 20, color=GRIS).rotate(PI / 2).next_to(ax, LEFT, buff=0.45)
    return ax, VGroup(nums, lx, ly)


class Video(Clase):
    # ---------- escena del ejercicio 1: recta de probabilidades + matriz ----------
    def montar_ejercicio(self, u0, rapido=False):
        linea = Line([xp(0), Y_LINEA, 0], [xp(1), Y_LINEA, 0], color=GRIS, stroke_width=3)
        marcas = VGroup()
        for k in range(11):
            p = k / 10
            marcas.add(Line([xp(p), Y_LINEA - 0.07, 0], [xp(p), Y_LINEA + 0.07, 0], color=GRIS, stroke_width=2))
            marcas.add(T(f"{p:.1f}".replace(".", ","), 14, color=GRIS).move_to([xp(p), Y_LINEA - 0.22, 0]))
        rot = VGroup(T("Fraude\nreal", 18, color=ROJO), T("Normal\nreal", 18, color=AZUL))
        rot[0].move_to([-5.75, Y_SI, 0])
        rot[1].move_to([-5.75, Y_NO, 0])
        toks, probs = VGroup(), VGroup()
        for n, f, p in TRANS:
            tk = ficha_t(n, f).move_to([xp(p), Y_SI if f else Y_NO, 0])
            toks.add(tk)
            pt = T(f"{p:.2f}".replace(".", ","), 14, color=GRIS)
            pt.next_to(tk, UP if f else DOWN, buff=0.06)
            probs.add(pt)
        u = ValueTracker(u0)
        umbral = always_redraw(lambda: DashedLine([xp(u.get_value()), 0.95, 0], [xp(u.get_value()), 2.95, 0],
                                                  color=AMARILLO, stroke_width=4))
        zona = always_redraw(lambda: Rectangle(width=max(0.01, xp(1) + 0.3 - xp(u.get_value())), height=2.0, stroke_width=0,
                                               fill_color=ROJO, fill_opacity=0.12)
                             .move_to([(xp(u.get_value()) + xp(1) + 0.3) / 2, 1.95, 0]))
        tu = always_redraw(lambda: T(f"umbral {u.get_value():.1f}".replace(".", ","), 18, color=AMARILLO, weight=BOLD)
                           .move_to([xp(u.get_value()), 3.15, 0]))
        # matriz
        celdas = VGroup()
        for (r, c), (k, txt, col) in ETIQ.items():
            celdas.add(Rectangle(width=CW, height=CH, stroke_color=col, stroke_width=3, fill_color=col,
                                 fill_opacity=0.08).move_to([CX[c], CY[r], 0]))
        cab = VGroup(T("Dice: fraude", 20, color=AMARILLO).move_to([CX[0], 0.5, 0]),
                     T("Dice: normal", 20, color=GRIS).move_to([CX[1], 0.5, 0]),
                     T("Real:\nfraude", 18, color=ROJO).move_to([-4.85, CY[0], 0]),
                     T("Real:\nnormal", 18, color=AZUL).move_to([-4.85, CY[1], 0]))
        tags = {k: etiqueta(k) for k in ETIQ}
        d = dict(linea=linea, marcas=marcas, rot=rot, toks=toks, probs=probs, u=u, umbral=umbral, zona=zona, tu=tu,
                 celdas=celdas, cab=cab, tags=tags)
        if rapido:
            self.play(FadeIn(VGroup(linea, marcas, rot, toks, probs)), run_time=1)
        return d

    def borrar(self, quedar, rt=0.6):
        """Como limpiar(), pero deja el título de la sección."""
        objs = [m for m in self.mobjects if m not in self.foreground_mobjects and m is not quedar]
        for m in objs:
            m.clear_updaters()
        if objs:
            self.play(*[FadeOut(m) for m in objs], run_time=rt)

    def colocar(self, d, u, copias=None, rt=1.5):
        """Mueve las copias de las fichas a su casilla para el umbral u (las crea si no existen)."""
        pos = posiciones(u)
        n = cuentas(u)
        nuevos = {k: etiqueta(k, n[k]) for k in ETIQ}
        if copias is None:
            copias = VGroup(*[d["toks"][i].copy().scale(0.95) for i in range(12)])
            self.play(*[copias[i].animate.move_to(pos[i]) for i in range(12)],
                      *[Transform(d["tags"][k], nuevos[k]) for k in ETIQ], run_time=rt)
        else:
            self.play(*[copias[i].animate.move_to(pos[i]) for i in range(12)],
                      *[Transform(d["tags"][k], nuevos[k]) for k in ETIQ], run_time=rt)
        return copias

    def construct(self):
        # ================= PORTADA =================
        self.portada("Evaluación, generalización y selección de modelos · diapositivas 15-32",
                     "Evaluación de modelos (2): las métricas", "📏")
        self.decir("Hola Pau. En este vídeo vamos a ver cómo se le pone nota a un modelo. A esas notas se les llama métricas.")
        self.decir("Y lo vamos a hacer con los números exactos de tu práctica: las doce transacciones del fraude y las seis viviendas. Así, lo que veas aquí te sirve directamente para el ejercicio.")
        self.limpiar()

        f = self.ficha("Métrica", "Un número que dice lo bien o lo mal que lo hace un modelo. Es como la nota de un examen.", "📏", AMARILLO)
        with self.voz("Primera palabra: métrica. Una métrica es simplemente un número que mide lo bien que lo hace un modelo. Como la nota de un examen. Y como en el instituto, hay muchas formas de poner nota."):
            self.play(FadeIn(f, shift=UP))
        self.limpiar()

        mapa = self.lista([
            ("🛣️", "1. Evaluar un clasificador: dos caminos"),
            ("🧩", "2. La matriz de confusión"),
            ("🎯", "3. Accuracy, precision, recall y F1"),
            ("💳", "4. Ejercicio 1: las 12 transacciones"),
            ("⚖️", "5. Clases desbalanceadas: el hospital"),
            ("🎚️", "6. Mover el umbral y contar euros"),
            ("📈", "7. Curvas ROC y Precision-Recall"),
            ("🔢", "8. Más de dos clases: macro, weighted, micro"),
            ("🏠", "9. Regresión: MAE, MSE, RMSE y R² (ejercicio 2)"),
            ("🍇", "10. Clustering: inercia, codo y silhouette"),
        ], size=24, buff=0.16)
        mapa.move_to(UP * 0.5)
        with self.voz("Este es el plan: diez pasos. Primero los clasificadores, que es lo más largo, luego la regresión y al final el clustering."):
            self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.3) for m in mapa], lag_ratio=0.12), run_time=3.5)
        self.limpiar()

        # ================= 1. DOS CAMINOS =================
        s = self.seccion(1, "Evaluar un clasificador: dos caminos")
        f = self.ficha("Clasificador", "Un modelo que mete cada caso en un grupo (una clase). Ej: ¿esta compra es fraude o normal?", "🗂️", AZUL)
        with self.voz("Un clasificador es un modelo que mete cada caso en un grupo. Por ejemplo, mira una compra con tarjeta y dice: fraude, o normal. A cada grupo se le llama clase."):
            self.play(FadeIn(f, shift=UP))
        self.borrar(s)
        robot = E("🤖", 110).shift(UP * 0.6)
        tarjeta = E("💳", 70).next_to(robot, LEFT, buff=1.6)
        fl0 = Arrow(tarjeta.get_right(), robot.get_left(), buff=0.15, color=GRIS)
        with self.voz("Le damos al modelo una transacción, o sea, un pago con tarjeta. Y el modelo nos puede contestar de dos maneras."):
            self.play(FadeIn(tarjeta), GrowArrow(fl0), FadeIn(robot))
        r1 = caja(T("«Fraude»", 34, color=ROJO, weight=BOLD), ROJO).shift(RIGHT * 4 + UP * 1.6)
        r2 = caja(T("0,82", 40, color=AMARILLO, weight=BOLD), AMARILLO).shift(RIGHT * 4 + DOWN * 0.6)
        a1 = Arrow(robot.get_right(), r1.get_left(), buff=0.15, color=ROJO)
        a2 = Arrow(robot.get_right(), r2.get_left(), buff=0.15, color=AMARILLO)
        t1 = T("una clase", 22, color=ROJO).next_to(r1, DOWN, buff=0.15)
        t2 = T("una probabilidad (score)", 22, color=AMARILLO).next_to(r2, DOWN, buff=0.15)
        with self.voz("Manera uno: directamente la clase. Esto es fraude. Punto."):
            self.play(GrowArrow(a1), FadeIn(r1), FadeIn(t1))
        with self.voz("Manera dos: una probabilidad. Por ejemplo, cero coma ochenta y dos, que quiere decir: estoy un ochenta y dos por ciento seguro de que es fraude. A este número también lo llaman score, que en inglés es puntuación."):
            self.play(GrowArrow(a2), FadeIn(r2), FadeIn(t2))
        self.borrar(s)
        fu = self.ficha("Umbral de decisión", "El listón: si la probabilidad llega al umbral, decimos «fraude». Como la nota de corte para aprobar.", "🎚️", AMARILLO)
        with self.voz("¿Y cómo se pasa de una probabilidad a una clase? Con un umbral. El umbral es un listón. Si la probabilidad llega al listón, decimos fraude. Si no llega, normal."):
            self.play(FadeIn(fu, shift=UP))
        with self.voz("Es como la nota de corte de un examen: con un cinco o más, apruebas. En los modelos, el listón por defecto es cero coma cinco."):
            self.play(fu.animate.scale(0.75).to_edge(UP, buff=0.9))
            barra = NumberLine(x_range=[0, 1, 0.1], length=9, color=GRIS).shift(DOWN * 1.2)
            corte = DashedLine(barra.n2p(0.5) + DOWN * 0.5, barra.n2p(0.5) + UP * 0.8, color=AMARILLO, stroke_width=5)
            izq = T("normal", 26, color=AZUL).move_to(barra.n2p(0.25) + UP * 0.5)
            der = T("fraude", 26, color=ROJO).move_to(barra.n2p(0.75) + UP * 0.5)
            ce = T("0", 22, color=GRIS).next_to(barra.n2p(0), DOWN)
            un = T("1", 22, color=GRIS).next_to(barra.n2p(1), DOWN)
            cc = T("0,5", 22, color=AMARILLO).next_to(barra.n2p(0.5), DOWN, buff=0.5)
            self.play(Create(barra), FadeIn(ce), FadeIn(un))
            self.play(Create(corte), FadeIn(cc), FadeIn(izq), FadeIn(der))
        self.borrar(s)
        c1 = VGroup(T("Camino 1: la clase", 30, color=AZUL, weight=BOLD),
                    T("clases  →  matriz de confusión", 24),
                    T("→  accuracy · precision · recall · F1", 24),
                    T("Nota para UN umbral concreto", 22, color=GRIS)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        c2 = VGroup(T("Camino 2: la probabilidad", 30, color=MORADO, weight=BOLD),
                    T("probabilidades  →  umbral", 24),
                    T("→  ROC-AUC · Precision-Recall", 24),
                    T("Nota para TODOS los umbrales", 22, color=GRIS)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        cam = VGroup(caja(c1, AZUL), caja(c2, MORADO)).arrange(RIGHT, buff=0.4).shift(DOWN * 0.1)
        if cam.width > 13:
            cam.scale_to_fit_width(13)
        with self.voz("Por eso el profesor habla de dos caminos. Camino uno: miramos las clases ya decididas, las ponemos en una tabla que se llama matriz de confusión y calculamos accuracy, precision, recall y F1. Son notas para un umbral concreto."):
            self.play(FadeIn(cam[0], shift=RIGHT))
        with self.voz("Camino dos: miramos las probabilidades y probamos muchos umbrales a la vez. De ahí salen las curvas ROC y Precision-Recall."):
            self.play(FadeIn(cam[1], shift=LEFT))
        frase = T("No hay una métrica buena para todo: depende de lo que cueste cada error.", 26, color=AMARILLO).move_to(DOWN * 2.15)
        with self.voz("Y la idea que lo resume todo: no existe una métrica que sirva para todos los problemas. Elegirla depende de lo que cueste, en la vida real, cada tipo de error."):
            self.play(Write(frase))
        self.limpiar()

        # ================= 2. MATRIZ DE CONFUSIÓN =================
        s = self.seccion(2, "La matriz de confusión")
        f1 = self.ficha("Positivo y negativo", "Positivo = la clase que buscamos (fraude). Negativo = lo demás (normal). No es «bueno» o «malo».", "🔍", ROJO).shift(UP * 1.2)
        with self.voz("Antes, dos palabras que confunden mucho. Positivo es la clase que estamos buscando. En nuestro caso, el fraude. Negativo es todo lo demás: las compras normales."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Ojo: positivo no significa bueno. Es como en un análisis médico: dar positivo es tener lo que buscan, aunque sea una mala noticia."):
            self.play(Indicate(f1))
        self.borrar(s)
        # matriz grande con el ejemplo de 100 transacciones
        W, H = 3.3, 1.45
        pos = {(0, 0): (-0.6, 0.9), (0, 1): (2.8, 0.9), (1, 0): (-0.6, -0.65), (1, 1): (2.8, -0.65)}
        datos = {(0, 0): ("TP", "30", "Verdadero positivo", VERDE, "✅"), (0, 1): ("FN", "5", "Falso negativo", ROJO, "🏃"),
                 (1, 0): ("FP", "10", "Falso positivo", NARANJA, "🔔"), (1, 1): ("TN", "55", "Verdadero negativo", VERDE, "✅")}
        rects, conts = {}, {}
        for k, (x, y) in pos.items():
            sig, num, nom, col, em = datos[k]
            rects[k] = Rectangle(width=W, height=H, stroke_color=col, stroke_width=3, fill_color=col, fill_opacity=0.1).move_to([x, y, 0])
            conts[k] = VGroup(T(sig, 34, color=col, weight=BOLD), T(nom, 18, color=col)).arrange(DOWN, buff=0.1).move_to([x - 0.35, y, 0])
        cabs = VGroup(T("El modelo dice: FRAUDE", 20, color=AMARILLO).move_to([-0.6, 1.95, 0]),
                      T("El modelo dice: NORMAL", 20, color=GRIS).move_to([2.8, 1.95, 0]),
                      T("De verdad era\nFRAUDE", 20, color=ROJO).move_to([-3.4, 0.9, 0]),
                      T("De verdad era\nNORMAL", 20, color=AZUL).move_to([-3.4, -0.65, 0]))
        with self.voz("La matriz de confusión es una tabla de dos por dos que compara lo que dijo el modelo con lo que era de verdad. En las filas, la verdad. En las columnas, lo que dijo el modelo."):
            self.play(FadeIn(cabs[2:]), *[Create(r) for r in rects.values()])
            self.play(FadeIn(cabs[:2]))
        with self.voz("Se llama de confusión porque te enseña exactamente en qué se confunde el modelo."):
            pass
        exp = {(0, 0): "Era fraude y el modelo dijo fraude. ¡Acierto! Hemos cazado al ladrón. Se llama verdadero positivo, en inglés true positive, TP.",
               (1, 1): "Era normal y dijo normal. También acierto: dejamos pasar a un cliente honrado. Verdadero negativo, true negative, TN.",
               (1, 0): "Era normal, pero el modelo dijo fraude. Es una falsa alarma: le bloqueamos la tarjeta a un cliente que no había hecho nada. Falso positivo, false positive, FP.",
               (0, 1): "Y el peor: era fraude y el modelo dijo normal. El fraude se nos escapa y el banco pierde el dinero. Falso negativo, false negative, FN."}
        for k in [(0, 0), (1, 1), (1, 0), (0, 1)]:
            with self.voz(exp[k]):
                self.play(FadeIn(conts[k], scale=0.8), rects[k].animate.set_fill(opacity=0.25))
        truco = T("Verdadero/Falso = ¿acertó?   ·   Positivo/Negativo = ¿qué dijo?", 24, color=AMARILLO).move_to(DOWN * 1.95)
        with self.voz("Truco para no liarte: la primera palabra, verdadero o falso, dice si el modelo acertó. La segunda, positivo o negativo, dice qué contestó el modelo."):
            self.play(Write(truco))
        nums = {}
        for k, (x, y) in pos.items():
            nums[k] = T("= " + datos[k][1], 40, color=WHITE, weight=BOLD).move_to([x + 1.05, y, 0])
        with self.voz("En el ejemplo del profesor hay cien transacciones. Treinta fraudes cazados, cincuenta y cinco normales bien dejados, diez falsas alarmas y cinco fraudes que se escapan."):
            self.play(FadeOut(truco), LaggedStart(*[FadeIn(nums[k], scale=1.4) for k in [(0, 0), (1, 1), (1, 0), (0, 1)]], lag_ratio=0.4), run_time=2.5)
        diag = VGroup(rects[(0, 0)], rects[(1, 1)])
        with self.voz("Fíjate: los aciertos siempre están en la diagonal. Y los errores, fuera de ella."):
            self.play(Indicate(diag, color=VERDE, scale_factor=1.05), run_time=1.5)
        self.limpiar()

        # ================= 3. MÉTRICAS =================
        s = self.seccion(3, "Accuracy, precision, recall y F1")
        mini = VGroup()
        for k, (x, y) in pos.items():
            sig, num, nom, col, em = datos[k]
            mini.add(VGroup(Rectangle(width=1.6, height=0.8, stroke_color=col, fill_color=col, fill_opacity=0.15),
                            T(f"{sig} = {num}", 22, color=col, weight=BOLD)))
        mini[0].move_to([-4.6, 2.2, 0]); mini[1].move_to([-3.0, 2.2, 0]); mini[2].move_to([-4.6, 1.4, 0]); mini[3].move_to([-3.0, 1.4, 0])
        mt = {k: mini[i] for i, k in enumerate(pos.keys())}
        self.play(FadeIn(mini))
        # accuracy
        fa = self.ficha("Accuracy (exactitud)", "De todas las predicciones, ¿qué parte fue correcta? Aciertos ÷ total.", "🎯", VERDE).scale(0.8).shift(RIGHT * 1.9 + UP * 1.8)
        with self.voz("La primera nota es la accuracy, que significa exactitud. Responde a: de todas las veces que el modelo contestó, ¿cuántas acertó?"):
            self.play(FadeIn(fa, shift=LEFT))
        acc = VGroup(T("Accuracy = (TP + TN) ÷ total", 32),
                     T("= (30 + 55) ÷ 100 = 0,85  →  85 %", 32, color=VERDE)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.6)
        with self.voz("Aciertos son los de la diagonal: TP más TN. Treinta más cincuenta y cinco, ochenta y cinco. Entre cien: cero coma ochenta y cinco. Un ochenta y cinco por ciento."):
            self.play(Indicate(mt[(0, 0)]), Indicate(mt[(1, 1)]), Write(acc[0]))
            self.play(Write(acc[1]))
        with self.voz("Ventaja: se entiende muy bien, se lo puedes contar a cualquiera. Pero tiene una trampa que veremos enseguida: con clases desbalanceadas, engaña."):
            self.play(Circumscribe(acc[1], color=AMARILLO))
        self.play(FadeOut(fa), FadeOut(acc))
        # precision
        fp_ = self.ficha("Precision", "Cuando el modelo dice «fraude», ¿cuántas veces tiene razón?", "🔔", NARANJA).scale(0.8).shift(RIGHT * 1.9 + UP * 1.8)
        with self.voz("Segunda nota: precision. Pregunta: de todas las veces que el modelo gritó fraude, ¿cuántas era fraude de verdad?"):
            self.play(FadeIn(fp_, shift=LEFT))
        pr = VGroup(T("Precision = TP ÷ (TP + FP)", 32),
                    T("= 30 ÷ (30 + 10) = 0,75  →  75 %", 32, color=NARANJA)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.6)
        with self.voz("Miramos solo la columna de dice fraude: treinta aciertos y diez falsas alarmas. Treinta entre cuarenta: cero coma setenta y cinco."):
            self.play(Indicate(mt[(0, 0)]), Indicate(mt[(1, 0)]), Write(pr[0]))
            self.play(Write(pr[1]))
        with self.voz("Es como un perro detector del aeropuerto: si ladra cien veces y solo en setenta y cinco había algo, su precision es del setenta y cinco por ciento. La precision baja con las falsas alarmas."):
            self.play(Circumscribe(pr[1], color=AMARILLO))
        self.play(FadeOut(fp_), FadeOut(pr))
        # recall
        fr = self.ficha("Recall (sensibilidad)", "De todos los fraudes que había de verdad, ¿cuántos encontró?", "🕵️", ROJO).scale(0.8).shift(RIGHT * 1.9 + UP * 1.8)
        with self.voz("Tercera: recall, que podríamos traducir como capacidad de encontrar. Pregunta: de todos los fraudes que había de verdad, ¿cuántos pilló el modelo?"):
            self.play(FadeIn(fr, shift=LEFT))
        rc = VGroup(T("Recall = TP ÷ (TP + FN)", 32),
                    T("= 30 ÷ (30 + 5) ≈ 0,857  →  85,7 %", 32, color=ROJO)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.6)
        with self.voz("Ahora miramos la fila de los fraudes reales: treinta cazados y cinco que se escaparon. Treinta entre treinta y cinco: cero coma ochocientos cincuenta y siete."):
            self.play(Indicate(mt[(0, 0)]), Indicate(mt[(0, 1)]), Write(rc[0]))
            self.play(Write(rc[1]))
        with self.voz("Volviendo al perro: si en el aeropuerto pasaron treinta y cinco maletas con droga y ladró a treinta, su recall es del ochenta y cinco coma siete por ciento. El recall baja con los fraudes que se escapan."):
            self.play(Circumscribe(rc[1], color=AMARILLO))
        self.borrar(s)
        resumen_pr = VGroup(
            VGroup(T("Precision", 30, color=NARANJA, weight=BOLD), T("«Cuando digo fraude,", 24), T("¿acierto?»", 24), T("La estropean los FP", 22, color=GRIS)).arrange(DOWN, buff=0.15),
            VGroup(T("Recall", 30, color=ROJO, weight=BOLD), T("«De los fraudes que hay,", 24), T("¿cuántos encuentro?»", 24), T("La estropean los FN", 22, color=GRIS)).arrange(DOWN, buff=0.15),
        ).arrange(RIGHT, buff=1.5).shift(UP * 0.3)
        with self.voz("Resumiendo: precision y recall hacen preguntas distintas. La precision se estropea con las falsas alarmas. El recall, con los fraudes que se escapan."):
            self.play(FadeIn(resumen_pr[0], shift=RIGHT), FadeIn(resumen_pr[1], shift=LEFT))
        self.borrar(s)
        # qué error importa más
        tq = T("¿Qué error nos importa más?", 36, color=AMARILLO, weight=BOLD).shift(UP * 2.4)
        izq = VGroup(E("🔔", 70), T("Priorizar PRECISION", 28, color=NARANJA, weight=BOLD),
                     T("Evitar falsas alarmas.", 22), T("Solo actuar si estás muy seguro:", 22),
                     T("la acción es cara o molesta.", 22)).arrange(DOWN, buff=0.15)
        der = VGroup(E("🏃", 70), T("Priorizar RECALL", 28, color=ROJO, weight=BOLD),
                     T("Que no se escape ningún positivo.", 22), T("Mejor alguna falsa alarma:", 22),
                     T("fraude, cribado médico.", 22)).arrange(DOWN, buff=0.15)
        VGroup(izq, der).arrange(RIGHT, buff=1.6).shift(DOWN * 0.4)
        with self.voz("¿Y cuál es más importante? Depende de qué error duela más."):
            self.play(Write(tq))
        with self.voz("Prioriza precision cuando una falsa alarma sale cara. Por ejemplo, una acción costosa que solo quieres hacer si estás muy seguro. Prefieres que se te escape algún caso antes que actuar sin motivo."):
            self.play(FadeIn(izq, shift=UP))
        with self.voz("Prioriza recall cuando lo grave es que se escape un positivo. Por ejemplo, en una primera detección de fraude, o en un cribado médico: es mucho peor no detectar a un enfermo que hacerle una prueba de más a alguien sano."):
            self.play(FadeIn(der, shift=UP))
        self.borrar(s)
        # F1
        ff = self.ficha("F1", "Una sola nota que mezcla precision y recall. Solo es alta si LAS DOS son altas.", "🤝", MORADO).scale(0.85).shift(UP * 1.7)
        with self.voz("Cuarta nota: F1. Junta precision y recall en un solo número. Sirve cuando quieres equilibrar las falsas alarmas y los que se escapan, sin que una sola de las dos mande."):
            self.play(FadeIn(ff, shift=UP))
        f1f = VGroup(T("F1 = 2 · P · R ÷ (P + R)", 32),
                     T("= 2 · 0,75 · 0,857 ÷ (0,75 + 0,857) ≈ 0,80", 30, color=MORADO)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.8)
        with self.voz("La fórmula: dos por precision por recall, dividido entre precision más recall. Con el ejemplo: dos por cero setenta y cinco por cero ochocientos cincuenta y siete, entre su suma. Sale más o menos cero coma ochenta."):
            self.play(Write(f1f[0]))
            self.play(Write(f1f[1]))
        self.borrar(s)
        fm = self.ficha("Media armónica", "Una media «exigente»: si uno de los dos números es muy bajo, el resultado se hunde.", "⛓️", MORADO).scale(0.85).shift(UP * 1.8)
        with self.voz("Esta fórmula se llama media armónica. Es una media exigente: si uno de los dos números es muy bajo, el resultado se hunde. Como una cadena: es tan fuerte como su eslabón más débil."):
            self.play(FadeIn(fm, shift=UP))
        cmp_ = VGroup(T("Precision = 1    Recall = 0", 30),
                      T("Media normal:  (1 + 0) ÷ 2 = 0,5   😐", 28, color=GRIS),
                      T("F1:  2 · 1 · 0 ÷ (1 + 0) = 0   ❌", 28, color=ROJO)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.8)
        with self.voz("Mira: un modelo con precision uno y recall cero. La media normal le daría un cero coma cinco, un aprobado raspado. Pero F1 le da un cero. Y es justo: un detector que no encuentra nada no sirve."):
            self.play(Write(cmp_[0]))
            self.play(FadeIn(cmp_[1], shift=RIGHT))
            self.play(FadeIn(cmp_[2], shift=RIGHT))
        self.limpiar()

        # ================= 4. EJERCICIO 1 =================
        s = self.seccion(4, "Ejercicio 1: las 12 transacciones")
        enun = VGroup(T("Ejercicio 1 · Fraude bancario", 34, color=AMARILLO, weight=BOLD),
                      T("12 transacciones: lo que eran de verdad y la probabilidad de fraude del modelo.", 24),
                      T("Regla: es FRAUDE si probabilidad ≥ umbral.", 26, color=ROJO)).arrange(DOWN, buff=0.35)
        with self.voz("Ahora, tu práctica. Ejercicio uno: doce transacciones. De cada una sabemos si era fraude de verdad y la probabilidad de fraude que le dio el modelo. La regla: decimos fraude si la probabilidad es mayor o igual que el umbral."):
            self.play(FadeIn(enun, shift=UP))
        self.play(FadeOut(enun))
        d = self.montar_ejercicio(0.5)
        with self.voz("Vamos a colocarlas en una recta, de cero a uno, según su probabilidad. Arriba, en rojo, las cinco que eran fraude de verdad. Abajo, en azul, las siete normales."):
            self.play(Create(d["linea"]), FadeIn(d["marcas"]), FadeIn(d["rot"]))
            self.play(LaggedStart(*[FadeIn(VGroup(t, p), shift=DOWN * 0.3) for t, p in zip(d["toks"], d["probs"])], lag_ratio=0.12), run_time=3)
        with self.voz("Ponemos el umbral en cero coma cinco. Todo lo que queda a la derecha de la línea amarilla, el modelo lo marca como fraude: de T uno a T seis."):
            self.play(FadeIn(d["zona"]), Create(d["umbral"]), FadeIn(d["tu"]))
        with self.voz("Debajo dibujamos la matriz de confusión vacía. Ahora vamos a meter cada transacción en su casilla."):
            self.play(Create(d["celdas"]), FadeIn(d["cab"]), *[FadeIn(t) for t in d["tags"].values()])
        pos5 = posiciones(0.5)
        copias = [None] * 12
        grupos = [([0], "T uno: cero noventa y cinco, por encima del umbral, así que el modelo dice fraude. Y era fraude. Acierto: va a la casilla TP."),
                  ([1], "T dos: cero ochenta y dos, el modelo dice fraude, pero era normal. Falsa alarma: casilla FP."),
                  ([2, 4], "T tres y T cinco, cero setenta y seis y cero cincuenta y ocho: el modelo dice fraude y eran fraude. Dos TP más."),
                  ([3, 5], "T cuatro y T seis, cero sesenta y ocho y cero cincuenta y cuatro: dice fraude pero eran normales. Dos falsas alarmas más."),
                  ([7, 9], "Ahora las de la izquierda del umbral, donde el modelo dice normal. T ocho y T diez eran fraude de verdad, con cero cuarenta y uno y cero veintisiete. Se escapan: casilla FN."),
                  ([6, 8, 10, 11], "Y T siete, T nueve, T once y T doce: el modelo dice normal y eran normales. Aciertos: casilla TN.")]
        for idx, texto in grupos:
            with self.voz(texto):
                anims = []
                for i in idx:
                    copias[i] = d["toks"][i].copy()
                    anims.append(copias[i].animate.scale(0.95).move_to(pos5[i]))
                self.play(*[Indicate(d["toks"][i], scale_factor=1.3) for i in idx], run_time=0.6)
                self.play(*anims, run_time=1.3)
        copias = VGroup(*copias)
        n5 = cuentas(0.5)
        with self.voz("Contamos. TP, tres. FP, tres. FN, dos. TN, cuatro. Tres más tres más dos más cuatro, doce: no se nos ha perdido ninguna."):
            self.play(*[Transform(d["tags"][k], etiqueta(k, n5[k])) for k in ETIQ], run_time=1.5)
        # métricas a la derecha
        xm = 4.45
        met = [("Accuracy = (TP+TN) ÷ total", "(3 + 4) ÷ 12 = 0,583", VERDE, [(0, 0), (1, 1)],
                "Accuracy: aciertos entre total. TP más TN, tres más cuatro, siete. Siete entre doce: cero coma quinientos ochenta y tres."),
               ("Precision = TP ÷ (TP+FP)", "3 ÷ (3 + 3) = 0,5", NARANJA, [(0, 0), (1, 0)],
                "Precision: de las seis que marcó como fraude, tres lo eran. Tres entre seis: cero coma cinco. La mitad de sus alarmas son falsas."),
               ("Recall = TP ÷ (TP+FN)", "3 ÷ (3 + 2) = 0,6", ROJO, [(0, 0), (0, 1)],
                "Recall: había cinco fraudes de verdad y ha pillado tres. Tres entre cinco: cero coma seis."),
               ("F1 = 2·P·R ÷ (P+R)", "2·0,5·0,6 ÷ 1,1 = 0,545", MORADO, [],
                "Y F1: dos por cero coma cinco por cero coma seis es cero coma seis. Entre uno coma uno, que es la suma: cero coma quinientos cuarenta y cinco.")]
        panel = VGroup()
        for i, (fo, cu, col, cas, voz) in enumerate(met):
            g = VGroup(T(fo, 17, color=col), T("= " + cu, 21, color=WHITE, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            g.move_to([xm, 0.45 - i * 0.78, 0]).align_to(np.array([2.3, 0, 0]), LEFT)
            panel.add(g)
            with self.voz(voz):
                rs = [SurroundingRectangle(d["celdas"][list(ETIQ.keys()).index(c)], color=AMARILLO, buff=0.03) for c in cas]
                self.play(FadeIn(g[0]), *[Create(r) for r in rs])
                self.play(Write(g[1]))
                if rs:
                    self.play(*[FadeOut(r) for r in rs], run_time=0.4)
        with self.voz("Estas son las cuatro notas con el umbral cero coma cinco. Apúntatelas, porque ahora vamos a mover el umbral y van a cambiar."):
            self.play(Circumscribe(panel, color=AMARILLO))
        self.limpiar()

        # ================= 5. DESBALANCEO =================
        s = self.seccion(5, "Clases desbalanceadas: el hospital")
        fd = self.ficha("Desbalanceo", "Cuando una clase es muchísimo más común que la otra. Ej: casi todas las compras son normales.", "⚖️", AZUL).scale(0.9)
        with self.voz("Ahora la trampa de la accuracy. Hay desbalanceo cuando una clase es muchísimo más frecuente que la otra. En la vida real pasa casi siempre: casi todas las compras son normales y casi toda la gente está sana."):
            self.play(FadeIn(fd, shift=UP))
        self.borrar(s)
        puntos = VGroup(*[Dot(radius=0.11, color=VERDE if i < 98 else ROJO) for i in range(100)]).arrange_in_grid(10, 10, buff=0.16)
        puntos.move_to(LEFT * 3.6 + DOWN * 0.1)
        ley = VGroup(T("Ejercicio 4 · Hospital", 28, color=AMARILLO, weight=BOLD),
                     T("10.000 pacientes", 24),
                     T("9.800 sanos", 24, color=VERDE),
                     T("200 enfermos", 24, color=ROJO),
                     T("(cada punto = 100 pacientes)", 18, color=GRIS)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).shift(RIGHT * 2.6 + UP * 0.9)
        with self.voz("Ejercicio cuatro de tu práctica: un hospital con diez mil pacientes. Nueve mil ochocientos sanos y doscientos enfermos. Cada puntito de aquí son cien pacientes: noventa y ocho verdes y solo dos rojos."):
            self.play(LaggedStart(*[FadeIn(p) for p in puntos], lag_ratio=0.01), FadeIn(ley), run_time=3)
        vago = VGroup(E("🤖", 60), T("Siempre dice: «sano»", 26, color=VERDE)).arrange(RIGHT, buff=0.3).shift(RIGHT * 2.6 + DOWN * 1.2)
        with self.voz("Ahora, un sistema vaguísimo que a todo el mundo le dice: estás sano. No mira nada, siempre lo mismo."):
            self.play(FadeIn(vago, shift=UP))
        a98 = T("Accuracy = 9.800 ÷ 10.000 = 98 %", 30, color=AMARILLO, weight=BOLD).shift(RIGHT * 2.3 + DOWN * 2.0)
        if a98.width > 7.6:
            a98.scale_to_fit_width(7.6)
        with self.voz("¿Su accuracy? Acierta con todos los sanos: nueve mil ochocientos de diez mil. ¡Un noventa y ocho por ciento! Parece un sistema buenísimo."):
            self.play(Write(a98))
        with self.voz("Pero no ha detectado ni a un solo enfermo. Los doscientos se van a casa sin tratamiento."):
            self.play(*[Flash(p, color=ROJO) for p in puntos[98:]], puntos[98:].animate.scale(1.8))
        self.borrar(s)
        hm = tabla([["", "Dice enfermo", "Dice sano"], ["Enfermo", "TP = 0", "FN = 200"], ["Sano", "FP = 0", "TN = 9.800"]],
                   [2.0, 2.4, 2.4], 24, 0.7,
                   [[WHITE, AMARILLO, GRIS], [ROJO, VERDE, ROJO], [AZUL, NARANJA, VERDE]]).shift(LEFT * 2.8 + UP * 0.9)
        cu = VGroup(T("Recall = 0 ÷ 200 = 0", 26, color=ROJO),
                    T("Precision = 0 ÷ 0 → se toma 0", 26, color=NARANJA),
                    T("F1 = 0", 26, color=MORADO)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(RIGHT * 3.2 + UP * 0.9)
        with self.voz("En la matriz se ve clarísimo: cero TP y doscientos FN. El recall es cero entre doscientos, cero. La precision sería cero entre cero, que no se puede calcular, y se toma como cero. Y F1, cero."):
            self.play(FadeIn(hm))
            self.play(LaggedStart(*[Write(c) for c in cu], lag_ratio=0.5), run_time=3)
        moraleja = T("Accuracy alta ≠ buen modelo. En cribado médico: prioriza el RECALL.", 26, color=AMARILLO).shift(DOWN * 1.4)
        if moraleja.width > 12.8:
            moraleja.scale_to_fit_width(12.8)
        with self.voz("Moraleja: una accuracy alta no significa un buen modelo. En un cribado médico, lo que importa es el recall, no dejarse a ningún enfermo. El profesor pone el mismo caso con fraude: diez mil transacciones, cien fraudes, y un modelo que siempre dice normal saca un noventa y nueve por ciento."):
            self.play(Write(moraleja))
        self.borrar(s)
        ts = T("¿Cómo se arregla?", 36, color=AMARILLO, weight=BOLD).shift(UP * 2.5)
        sol = self.lista([("🎯", "Usar métricas adecuadas: precision, recall, F1, ROC-AUC"),
                          ("⚖️", "class_weight='balanced': los fallos con la clase rara pesan más"),
                          ("📑", "Oversampling: añadir más ejemplos de la clase rara"),
                          ("✂️", "Undersampling: quitar ejemplos de la clase común"),
                          ("🎚️", "Ajustar el umbral de decisión")], size=24, buff=0.3).shift(DOWN * 0.3)
        self.play(Write(ts))
        with self.voz("Soluciones. La primera: no mirar solo la accuracy, sino precision, recall, F1 o ROC-AUC."):
            self.play(FadeIn(sol[0], shift=RIGHT))
        with self.voz("La segunda: class weight igual a balanced, en scikit-learn. Le dice al modelo que equivocarse con un enfermo cuenta mucho más que equivocarse con un sano. Aquí, unas cuarenta y nueve veces más, porque hay cuarenta y nueve sanos por cada enfermo."):
            self.play(FadeIn(sol[1], shift=RIGHT))
        with self.voz("Tercera, oversampling, que significa sobremuestreo: repetir o fabricar más ejemplos de la clase rara, para que el modelo los vea más. Como estudiar más los temas que menos salen."):
            self.play(FadeIn(sol[2], shift=RIGHT))
        with self.voz("Cuarta, undersampling, submuestreo: quitar ejemplos de la clase común, para equilibrar. Y quinta: mover el umbral. Esto último lo vamos a ver ahora con tu ejercicio."):
            self.play(FadeIn(sol[3], shift=RIGHT))
            self.play(FadeIn(sol[4], shift=RIGHT))
        self.borrar(s)
        cod = codigo(["from sklearn.linear_model import LogisticRegression",
                      "modelo = LogisticRegression(class_weight='balanced')"], 24)
        with self.voz("En el código es una sola palabra al crear el modelo. Por ejemplo, en una regresión logística, o en un árbol, que ya lo usaste en la práctica de Random Forest."):
            self.play(FadeIn(cod))
        self.limpiar()

        # ================= 6. UMBRAL =================
        s = self.seccion(6, "Mover el umbral y contar euros")
        with self.voz("El umbral por defecto es cero coma cinco, pero se puede mover. Si lo bajas, el modelo marca más cosas como fraude. Si lo subes, marca menos. Vamos a verlo con tus doce transacciones."):
            pass
        d = self.montar_ejercicio(0.5, rapido=True)
        self.play(FadeIn(d["zona"]), Create(d["umbral"]), FadeIn(d["tu"]), Create(d["celdas"]), FadeIn(d["cab"]),
                  *[FadeIn(t) for t in d["tags"].values()])
        copias = self.colocar(d, 0.5)
        xm = 2.35
        def panel_u(u, acc, pre, rec, f1):
            g = VGroup(T(f"Umbral {u}", 22, color=AMARILLO, weight=BOLD),
                       T(f"Accuracy  {acc}", 20, color=VERDE), T(f"Precision {pre}", 20, color=NARANJA),
                       T(f"Recall    {rec}", 20, color=ROJO), T(f"F1        {f1}", 20, color=MORADO)).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
            return g.move_to([4.4, -0.6, 0]).align_to(np.array([xm, 0, 0]), LEFT)
        p = panel_u("0,5", "7/12 = 0,583", "3/6 = 0,5", "3/5 = 0,6", "0,545")
        with self.voz("Aquí está el punto de partida, con el umbral en cero coma cinco: tres TP, tres FP, dos FN y cuatro TN."):
            self.play(FadeIn(p))
        with self.voz("Bajamos el umbral a cero coma tres. Ahora el modelo es más desconfiado: marca como fraude de T uno a T nueve."):
            self.play(d["u"].animate.set_value(0.3), run_time=2)
        with self.voz("T ocho, que era fraude, ya no se escapa: pasa de FN a TP. Pero T siete y T nueve, que eran normales, se convierten en falsas alarmas."):
            self.play(Indicate(d["toks"][7]), Indicate(d["toks"][6]), Indicate(d["toks"][8]))
            self.colocar(d, 0.3, copias)
        p2 = panel_u("0,3", "6/12 = 0,5", "4/9 = 0,444", "4/5 = 0,8", "0,571")
        with self.voz("Resultado: cuatro TP, cinco FP, un FN y dos TN. El recall sube a cero coma ocho: cazamos cuatro de cinco. La precision baja a cero coma cuatro cuatro cuatro. Y la accuracy baja a cero coma cinco."):
            self.play(Transform(p, p2))
        with self.voz("Ahora al revés: subimos el umbral a cero coma siete. El modelo se vuelve confiado: solo marca de T uno a T tres."):
            self.play(d["u"].animate.set_value(0.7), run_time=2.5)
            self.colocar(d, 0.7, copias)
        p3 = panel_u("0,7", "8/12 = 0,667", "2/3 = 0,667", "2/5 = 0,4", "0,5")
        with self.voz("Dos TP, una sola falsa alarma, tres fraudes que se escapan y seis TN. La precision sube a cero coma seis seis siete, pero el recall se hunde a cero coma cuatro. Y fíjate: la accuracy es la más alta de las tres, cero coma seis seis siete."):
            self.play(Transform(p, p3))
        with self.voz("Esa es la regla: bajar el umbral sube el recall y trae más falsas alarmas. Subirlo puede subir la precision, pero se escapan más positivos."):
            self.play(Circumscribe(p, color=AMARILLO))
        self.borrar(s)
        filas = [["Umbral", "TP", "FP", "FN", "TN", "Accuracy", "Precision", "Recall", "F1"],
                 ["0,3", "4", "5", "1", "2", "0,500", "0,444", "0,8", "0,571"],
                 ["0,5", "3", "3", "2", "4", "0,583", "0,5", "0,6", "0,545"],
                 ["0,7", "2", "1", "3", "6", "0,667", "0,667", "0,4", "0,5"]]
        cols = [[AMARILLO, VERDE, NARANJA, ROJO, VERDE, VERDE, NARANJA, ROJO, MORADO]] + [[WHITE] * 9 for _ in range(3)]
        tb = tabla(filas, [1.3, 0.8, 0.8, 0.8, 0.8, 1.6, 1.6, 1.3, 1.2], 24, 0.65, cols).shift(UP * 0.9)
        linea_t = Line(tb[0].get_left() + DOWN * 0.33, tb[0].get_right() + DOWN * 0.33, color=GRIS, stroke_width=1.5)
        with self.voz("Las tres situaciones juntas, en una tabla. Esta tabla es justo la que te pide la práctica."):
            self.play(FadeIn(tb), Create(linea_t))
        r07 = SurroundingRectangle(VGroup(tb[3][5]), color=AMARILLO)
        r07b = SurroundingRectangle(VGroup(tb[3][3]), color=ROJO)
        with self.voz("Mira la columna de accuracy: el mejor es el umbral cero coma siete. ¿Será el mejor modelo? Pues es justo el que más fraudes deja escapar: tres de cinco."):
            self.play(Create(r07))
            self.play(Create(r07b))
        with self.voz("Para decidir de verdad hay que hacer lo que hacen los bancos: contar euros."):
            pass
        self.borrar(s)
        regla = VGroup(T("Cada fraude que se escapa (FN) = 1.000 €", 28, color=ROJO),
                       T("Cada falsa alarma (FP) = 50 €", 28, color=NARANJA),
                       T("Coste = FN · 1.000 + FP · 50", 30, color=AMARILLO, weight=BOLD)).arrange(DOWN, buff=0.25).shift(UP * 2.0)
        with self.voz("El enunciado dice: cada fraude que se escapa le cuesta al banco mil euros. Cada falsa alarma, cincuenta euros: una llamada al cliente y un rato de molestia."):
            self.play(FadeIn(regla[0]), FadeIn(regla[1]))
        with self.voz("Así que el coste total es: número de FN por mil, más número de FP por cincuenta."):
            self.play(Write(regla[2]))
        esc = 0.0016
        datos_c = [("0,3", 1, 5), ("0,5", 2, 3), ("0,7", 3, 1)]
        barras = VGroup()
        for i, (u, fn, fp) in enumerate(datos_c):
            y = 0.35 - i * 0.95
            et = T(f"Umbral {u}", 24, color=AMARILLO).move_to([-5.3, y, 0])
            b1 = Rectangle(width=fn * 1000 * esc, height=0.55, fill_color=ROJO, fill_opacity=0.85, stroke_width=0)
            b2 = Rectangle(width=fp * 50 * esc, height=0.55, fill_color=NARANJA, fill_opacity=0.95, stroke_width=0)
            b1.move_to([-4.2 + b1.width / 2, y, 0])
            b2.next_to(b1, RIGHT, buff=0)
            cuenta = T(f"{fn}·1.000 + {fp}·50 = {fn*1000+fp*50:,} €".replace(",", "."), 22).next_to(b2, RIGHT, buff=0.2)
            barras.add(VGroup(et, b1, b2, cuenta))
        voces = ["Umbral cero coma tres: un FN y cinco FP. Mil más doscientos cincuenta: mil doscientos cincuenta euros.",
                 "Umbral cero coma cinco: dos FN y tres FP. Dos mil más ciento cincuenta: dos mil ciento cincuenta euros.",
                 "Umbral cero coma siete: tres FN y un FP. Tres mil más cincuenta: tres mil cincuenta euros."]
        for b, v in zip(barras, voces):
            with self.voz(v):
                self.play(FadeIn(b[0]), GrowFromEdge(b[1], LEFT), run_time=1)
                self.play(GrowFromEdge(b[2], LEFT), Write(b[3]), run_time=1)
        gana = VGroup(E("🏆", 50), T("¡Gana 0,3!", 28, color=VERDE, weight=BOLD)).arrange(RIGHT, buff=0.2).next_to(barras[0][3], RIGHT, buff=0.3)
        if gana.get_right()[0] > 6.4:
            gana.shift(LEFT * (gana.get_right()[0] - 6.4))
        with self.voz("Gana el cero coma tres, con mucha diferencia. ¿Por qué? Porque un fraude que se escapa cuesta lo mismo que veinte falsas alarmas. Compensa molestar a algún cliente de más con tal de no dejar escapar fraudes."):
            self.play(FadeIn(gana, scale=0.6))
        with self.voz("Y el de mejor accuracy, el cero coma siete, es el más caro de todos. La accuracy engaña porque cuenta todos los errores igual, y aquí un FN vale veinte veces más que un FP."):
            self.play(Indicate(barras[2], color=ROJO))
        self.borrar(s)
        regla2 = T("¿Y si cada falsa alarma costara 500 €?", 30, color=AMARILLO, weight=BOLD).shift(UP * 2.3)
        emp = VGroup(T("0,3:  1·1.000 + 5·500 = 3.500 €", 28),
                     T("0,5:  2·1.000 + 3·500 = 3.500 €", 28),
                     T("0,7:  3·1.000 + 1·500 = 3.500 €", 28)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(UP * 0.4)
        with self.voz("La práctica también pregunta: ¿y si cada falsa alarma costara quinientos euros? Hacemos las cuentas otra vez."):
            self.play(Write(regla2))
        with self.voz("Cero coma tres: mil más dos mil quinientos, tres mil quinientos. Cero coma cinco: dos mil más mil quinientos, tres mil quinientos. Cero coma siete: tres mil más quinientos, tres mil quinientos. ¡Empate a tres!"):
            self.play(LaggedStart(*[Write(e) for e in emp], lag_ratio=0.7), run_time=4)
        conc = VGroup(T("«El 0,5 es el mejor porque es el de por defecto» → FALSO", 26, color=ROJO),
                      T("El mejor umbral depende del coste de cada error.", 26, color=VERDE),
                      T("Y el umbral se elige con validation, nunca con test.", 26, color=AMARILLO)).arrange(DOWN, buff=0.25).shift(DOWN * 1.5)
        with self.voz("Así que la frase el cero coma cinco es el mejor porque es el que viene por defecto es falsa. El mejor umbral depende de lo que cueste cada error."):
            self.play(FadeIn(conc[0]), FadeIn(conc[1]))
        with self.voz("Y un detalle que el profesor remarca: el umbral se ajusta con los datos de validación, nunca con los de test. El test se guarda para el examen final."):
            self.play(FadeIn(conc[2]))
        self.limpiar()

        # ================= 7. ROC Y PR =================
        s = self.seccion(7, "Curvas ROC y Precision-Recall")
        with self.voz("Hasta ahora hemos probado tres umbrales a mano. Las curvas hacen lo mismo pero con todos los umbrales posibles a la vez. Es el camino dos del principio."):
            pass
        defs = VGroup(
            self.ficha("TPR (True Positive Rate)", "Es el recall con otro nombre: qué parte de los fraudes cazamos.", "🕵️", ROJO).scale(0.7),
            self.ficha("FPR (False Positive Rate)", "Qué parte de los normales hemos acusado sin razón. FP ÷ (FP + TN).", "🔔", NARANJA).scale(0.7),
        ).arrange(DOWN, buff=0.3).shift(DOWN * 0.1)
        with self.voz("La curva ROC usa dos números. TPR, la tasa de verdaderos positivos, que es el recall de toda la vida: qué parte de los fraudes cazamos."):
            self.play(FadeIn(defs[0], shift=UP))
        with self.voz("Y FPR, la tasa de falsos positivos: de todos los normales, qué parte hemos acusado sin razón. FP dividido entre FP más TN."):
            self.play(FadeIn(defs[1], shift=UP))
        self.borrar(s)
        ax, deco = ejes([0, 1, 0.2], [0, 1, 0.2], 4.6, 4.3, "FPR (falsas alarmas entre los normales)", "TPR = Recall",
                        [(0, "0"), (0.5, "0,5"), (1, "1")], [(0, "0"), (0.5, "0,5"), (1, "1")], LEFT * 2.6 + UP * 0.55)
        diag = DashedLine(ax.c2p(0, 0), ax.c2p(1, 1), color=GRIS)
        tdiag = T("azar", 20, color=GRIS).move_to(ax.c2p(0.72, 0.58))
        # curva ROC de las 12 transacciones
        pts = [(0, 0)]
        tp = fp = 0
        for n, fr, p in sorted(TRANS, key=lambda t: -t[2]):
            if fr:
                tp += 1
            else:
                fp += 1
            pts.append((fp / 7, tp / 5))
        escalera = VMobject(color=AZUL, stroke_width=5).set_points_as_corners([ax.c2p(x, y) for x, y in pts])
        area = Polygon(*[ax.c2p(x, y) for x, y in pts], ax.c2p(1, 0), stroke_width=0, fill_color=AZUL, fill_opacity=0.25)
        with self.voz("Dibujamos los ejes: abajo, la tasa de falsas alarmas. A la izquierda, el recall. Lo ideal es estar arriba a la izquierda: cazarlo todo sin acusar a nadie."):
            self.play(Create(ax), FadeIn(deco))
        with self.voz("La diagonal es lo que haría un modelo que tira una moneda al aire: el azar. Un modelo que queda sobre la diagonal no distingue nada."):
            self.play(Create(diag), FadeIn(tdiag))
        tres = [(1 / 7, 0.4, "0,7"), (3 / 7, 0.6, "0,5"), (5 / 7, 0.8, "0,3")]
        dots = VGroup()
        for x, y, u in tres:
            dt = Dot(ax.c2p(x, y), color=AMARILLO, radius=0.09)
            lb = T(u, 18, color=AMARILLO).next_to(dt, UL, buff=0.05)
            dots.add(VGroup(dt, lb))
        info = VGroup(T("Tus tres umbrales:", 22, color=AMARILLO),
                      T("0,7 → FPR 1/7, recall 0,4", 20),
                      T("0,5 → FPR 3/7, recall 0,6", 20),
                      T("0,3 → FPR 5/7, recall 0,8", 20)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.6, 1.9, 0])
        with self.voz("Ahora ponemos tus tres umbrales. Con cero coma siete: una falsa alarma de siete normales, y recall cero coma cuatro. Con cero coma cinco: tres de siete, y cero coma seis. Con cero coma tres: cinco de siete, y cero coma ocho."):
            self.play(FadeIn(info[0]))
            for dt, ln in zip(dots, info[1:]):
                self.play(FadeIn(dt, scale=1.5), FadeIn(ln), run_time=0.9)
        with self.voz("Si probamos todos los umbrales, desde uno hasta cero, y unimos los puntos, sale esta escalera. Esa es la curva ROC de tus doce transacciones."):
            self.play(Create(escalera), run_time=3)
        fauc = VGroup(T("AUC = área bajo la curva", 24, color=AZUL, weight=BOLD),
                      T("≈ 0,5 → como el azar", 22, color=GRIS),
                      T("cerca de 1 → distingue muy bien", 22, color=VERDE),
                      T("Aquí: 23/35 ≈ 0,66", 22, color=AMARILLO)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.6, -0.6, 0])
        with self.voz("Y AUC significa área bajo la curva: cuánto espacio queda pintado debajo. Si vale más o menos cero coma cinco, el modelo es como el azar. Cuanto más cerca de uno, mejor separa los fraudes de los normales."):
            self.play(FadeIn(area), FadeIn(fauc[:3]))
        with self.voz("Con tus datos sale unos cero coma sesenta y seis. Mejor que una moneda, pero bastante lejos de uno."):
            self.play(Write(fauc[3]))
        self.borrar(s)
        ax2, deco2 = ejes([0, 1, 0.2], [0, 1, 0.2], 4.6, 4.3, "Recall", "Precision",
                          [(0, "0"), (0.5, "0,5"), (1, "1")], [(0, "0"), (0.5, "0,5"), (1, "1")], LEFT * 2.6 + UP * 0.55)
        gen = ax2.plot(lambda x: 0.98 - 0.25 * x - 0.42 * x ** 3, x_range=[0, 1], color=GRIS, stroke_width=3, stroke_opacity=0.6)
        ppr = [(0.4, 2 / 3, "0,7"), (0.6, 0.5, "0,5"), (0.8, 4 / 9, "0,3")]
        dpr = VGroup()
        for x, y, u in ppr:
            dt = Dot(ax2.c2p(x, y), color=AMARILLO, radius=0.09)
            dpr.add(VGroup(dt, T(u, 18, color=AMARILLO).next_to(dt, UR, buff=0.05)))
        lpr = VMobject(color=AMARILLO, stroke_width=3).set_points_as_corners([ax2.c2p(x, y) for x, y, _ in ppr])
        with self.voz("La otra curva es la de Precision-Recall. Abajo el recall y a la izquierda la precision. Cada punto es otro umbral. Esta gris es una curva típica: al ir hacia la derecha, el recall sube y la precision normalmente baja."):
            self.play(Create(ax2), FadeIn(deco2))
            self.play(Create(gen), run_time=2)
        with self.voz("Tus tres umbrales: cero coma siete, recall cero coma cuatro y precision cero coma seis seis siete. Cero coma cinco: cero coma seis y cero coma cinco. Cero coma tres: cero coma ocho y cero coma cuatro cuatro cuatro. Siempre el mismo tira y afloja."):
            self.play(LaggedStart(*[FadeIn(dd, scale=1.5) for dd in dpr], lag_ratio=0.5), Create(lpr), run_time=3)
        cuando = VGroup(T("¿Cuándo usarla?", 24, color=AMARILLO, weight=BOLD),
                        T("Cuando los positivos son pocos", 21),
                        T("(desbalanceo): la ROC puede", 21),
                        T("salir demasiado optimista.", 21),
                        T("Mejor mirar las dos curvas.", 21, color=VERDE)).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([3.7, 0.9, 0])
        with self.voz("¿Cuándo es mejor esta curva? Cuando los positivos son muy poquitos, como en el fraude real. Ahí la curva ROC puede salir demasiado optimista."):
            self.play(FadeIn(cuando[:4]))
        ej = VGroup(T("9.900 normales, 100 fraudes", 20, color=GRIS),
                    T("99 falsas alarmas → FPR = 1 % 😎", 20),
                    T("cazo 80 → precision 80/179 ≈ 45 % 😬", 20)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([3.7, -1.3, 0])
        with self.voz("Por ejemplo: con nueve mil novecientos normales, noventa y nueve falsas alarmas son solo un uno por ciento de FPR, y la ROC queda preciosa. Pero si cazo ochenta fraudes, la precision es ochenta entre ciento setenta y nueve: menos de la mitad de mis alarmas son reales."):
            self.play(FadeIn(ej))
        with self.voz("Por eso el profesor dice que las dos curvas se complementan y conviene mirarlas juntas."):
            self.play(FadeIn(cuando[4]))
        self.limpiar()

        # ================= 8. MULTICLASE =================
        s = self.seccion(8, "Más de dos clases: macro, weighted, micro")
        with self.voz("¿Y si hay más de dos clases? Por ejemplo, un modelo que clasifica correos en normal, spam o fraude. Entonces se calcula precision, recall y F1 para cada clase por separado. Y luego hay que resumirlo en un número."):
            pass
        cl = tabla([["Clase", "Correos", "F1 de la clase"], ["Normal", "80", "0,9"], ["Spam", "15", "0,8"], ["Fraude", "5", "0,2"]],
                   [2.2, 1.8, 2.6], 26, 0.6,
                   [[AMARILLO] * 3, [AZUL, WHITE, WHITE], [MORADO, WHITE, WHITE], [ROJO, WHITE, ROJO]]).shift(UP * 1.6)
        self.play(FadeIn(cl))
        mac = VGroup(T("Macro", 26, color=AZUL, weight=BOLD),
                     T("(0,9 + 0,8 + 0,2) ÷ 3 = 0,63", 24)).arrange(RIGHT, buff=0.4)
        wei = VGroup(T("Weighted", 26, color=VERDE, weight=BOLD),
                     T("(0,9·80 + 0,8·15 + 0,2·5) ÷ 100 = 0,85", 24)).arrange(RIGHT, buff=0.4)
        mic = VGroup(T("Micro", 26, color=NARANJA, weight=BOLD),
                     T("suma todos los TP, FP y FN y calcula una vez = accuracy", 22)).arrange(RIGHT, buff=0.4)
        bloque = VGroup(mac, wei, mic).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(DOWN * 1.0)
        if bloque.width > 12.8:
            bloque.scale_to_fit_width(12.8)
        with self.voz("Macro: la media de toda la vida. Sumas los tres F1 y divides entre tres. Todas las clases pesan igual, aunque una tenga ochenta correos y otra cinco. Sale cero coma sesenta y tres."):
            self.play(FadeIn(mac, shift=RIGHT))
        with self.voz("Weighted, que significa ponderada: cada clase pesa según cuántos ejemplos tiene. La clase normal, con ochenta correos, manda mucho. Sale cero coma ochenta y cinco."):
            self.play(FadeIn(wei, shift=RIGHT))
        with self.voz("Y micro: junta todos los aciertos y errores de todas las clases y calcula una sola vez. En multiclase, eso es lo mismo que la accuracy."):
            self.play(FadeIn(mic, shift=RIGHT))
        with self.voz("¿Ves el peligro? El weighted dice cero coma ochenta y cinco y parece genial, pero la clase fraude tiene un F1 de cero coma dos: el modelo casi no detecta los fraudes. Por eso hay que mirar siempre el informe clase por clase."):
            self.play(Indicate(cl[3], color=ROJO), Circumscribe(wei, color=ROJO))
        self.limpiar()

        # ================= 9. REGRESIÓN =================
        s = self.seccion(9, "Regresión: MAE, MSE, RMSE y R²")
        fr_ = self.ficha("Regresión", "Predecir un NÚMERO (un precio, una temperatura). Aquí no hay clases ni umbrales: medimos cuánto nos equivocamos.", "🏠", VERDE).scale(0.9)
        with self.voz("Cambiamos de tipo de problema. En regresión el modelo predice un número, por ejemplo el precio de una casa. Aquí no hay clases ni umbrales: medimos el tamaño del error."):
            self.play(FadeIn(fr_, shift=UP))
        self.borrar(s)
        fe = self.ficha("Error", "Predicción menos valor real. Si la casa vale 200.000 € y digo 190.000 €, me equivoco en 10.000 €.", "📏", AMARILLO).scale(0.9)
        with self.voz("El error de cada casa es la distancia entre lo que dijo el modelo y lo que valía. El ejemplo del profesor: una casa de doscientos mil euros, el modelo dice ciento noventa mil. Error: diez mil euros."):
            self.play(FadeIn(fe, shift=UP))
        self.borrar(s)
        real = [150, 180, 200, 220, 250, 300]
        A = [155, 175, 205, 225, 245, 260]
        B = [160, 190, 190, 230, 260, 290]
        filas = [["Casa", "Real", "A", "Error A", "B", "Error B"]]
        for i in range(6):
            filas.append([f"V{i+1}", str(real[i]), str(A[i]), f"{A[i]-real[i]:+d}".replace("+", "+"), str(B[i]), f"{B[i]-real[i]:+d}"])
        colr = [[AMARILLO, WHITE, AZUL, AZUL, MORADO, MORADO]] + [[GRIS, WHITE, AZUL, AZUL, MORADO, MORADO] for _ in range(6)]
        tv = tabla(filas, [1.1, 1.1, 1.1, 1.5, 1.1, 1.5], 24, 0.48, colr).move_to([-2.8, 0.45, 0])
        tit = T("Ejercicio 2 · Viviendas (miles de €)", 26, color=AMARILLO, weight=BOLD).move_to([3.4, 2.6, 0])
        with self.voz("Ejercicio dos de tu práctica: seis viviendas, con su precio real en miles de euros, y lo que predicen dos modelos, A y B."):
            self.play(Write(tit))
            self.play(FadeIn(VGroup(*[VGroup(*f[:3], f[4]) for f in tv])))
        with self.voz("Restamos predicción menos real. Modelo A: se equivoca en cinco en las cinco primeras casas, pero en la sexta, V seis, dice doscientos sesenta y valía trescientos: menos cuarenta."):
            self.play(LaggedStart(*[FadeIn(f[3], shift=LEFT * 0.2) for f in tv], lag_ratio=0.15), run_time=2)
            self.play(Indicate(tv[6][3], color=ROJO, scale_factor=1.4))
        with self.voz("Modelo B: falla por diez en todas. Ni más ni menos."):
            self.play(LaggedStart(*[FadeIn(f[5], shift=LEFT * 0.2) for f in tv], lag_ratio=0.15), run_time=2)
        # MAE
        fmae = VGroup(T("MAE: error absoluto medio", 24, color=VERDE, weight=BOLD),
                      T("media de los errores sin signo", 20, color=GRIS),
                      T("A: (5+5+5+5+5+40) ÷ 6 = 65 ÷ 6 = 10,833", 20),
                      T("B: (10·6) ÷ 6 = 10", 20)).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([3.6, 1.3, 0])
        with self.voz("Primera métrica: MAE, el error absoluto medio. Absoluto significa quitarle el signo: equivocarse por arriba o por abajo cuenta igual. Y medio, que hacemos la media."):
            self.play(FadeIn(fmae[:2]))
        with self.voz("Modelo A: cinco más cinco más cinco más cinco más cinco más cuarenta, sesenta y cinco. Entre seis: diez coma ocho tres tres. Modelo B: diez en todas, MAE diez. Gana B, por poco."):
            self.play(Write(fmae[2]))
            self.play(Write(fmae[3]))
        with self.voz("Lo bueno del MAE: está en las mismas unidades que el precio. Un MAE de diez quiere decir: me equivoco, de media, en diez mil euros. Y todos los errores pesan lo mismo, ni más ni menos."):
            self.play(Circumscribe(fmae, color=VERDE))
        fmse = VGroup(T("MSE: error cuadrático medio", 24, color=NARANJA, weight=BOLD),
                      T("media de los errores AL CUADRADO", 20, color=GRIS),
                      T("A: (25·5 + 1.600) ÷ 6 = 1.725 ÷ 6 = 287,5", 20),
                      T("B: (100·6) ÷ 6 = 100", 20)).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([3.6, -0.9, 0])
        with self.voz("Segunda: MSE, el error cuadrático medio. Cada error se multiplica por sí mismo antes de hacer la media. Cinco al cuadrado, veinticinco. Pero cuarenta al cuadrado: ¡mil seiscientos!"):
            self.play(FadeIn(fmse[:2]))
        with self.voz("Modelo A: cinco veces veinticinco, ciento veinticinco, más mil seiscientos: mil setecientos veinticinco. Entre seis, doscientos ochenta y siete coma cinco. Modelo B: diez al cuadrado es cien en cada casa, MSE cien."):
            self.play(Write(fmse[2]))
            self.play(Write(fmse[3]))
        self.borrar(s)
        # barras de errores al cuadrado
        tt = T("¿Por qué V6 lo estropea todo? Errores al cuadrado del modelo A", 26, color=AMARILLO).shift(UP * 2.6)
        if tt.width > 12.5:
            tt.scale_to_fit_width(12.5)
        base_y = -1.9
        bars = VGroup()
        for i, e in enumerate([5, 5, 5, 5, 5, 40]):
            h = e * e / 1600 * 3.6
            b = Rectangle(width=1.1, height=max(h, 0.04), fill_color=ROJO if i == 5 else AZUL, fill_opacity=0.9, stroke_width=0)
            b.move_to([-4.5 + i * 1.6, base_y + b.height / 2, 0])
            lb = T(f"V{i+1}", 22, color=GRIS).next_to([b.get_center()[0], base_y, 0], DOWN, buff=0.12)
            vl = T(f"{e*e:,}".replace(",", "."), 22).next_to(b, UP, buff=0.1)
            bars.add(VGroup(b, lb, vl))
        with self.voz("Mira los errores al cuadrado de A, uno por casa. Las cinco primeras, veinticinco cada una: casi no se ven. V seis: mil seiscientos."):
            self.play(Write(tt))
            self.play(LaggedStart(*[GrowFromEdge(bb[0], DOWN) for bb in bars], lag_ratio=0.3), FadeIn(VGroup(*[bb[1] for bb in bars])), run_time=3)
            self.play(FadeIn(VGroup(*[bb[2] for bb in bars])))
        pct = T("1.600 de 1.725 = 93 % del error", 28, color=ROJO, weight=BOLD).move_to([1.2, 1.3, 0])
        with self.voz("V seis aporta mil seiscientos de los mil setecientos veinticinco. ¡Un noventa y tres por ciento de todo el error al cuadrado viene de una sola casa! Al elevar al cuadrado, los errores grandes pesan muchísimo más."):
            self.play(Write(pct), Indicate(bars[5], color=ROJO))
        self.borrar(s)
        frm = VGroup(T("RMSE = √MSE  (raíz del error cuadrático medio)", 28, color=MORADO, weight=BOLD),
                     T("A: √287,5 = 16,956", 30),
                     T("B: √100 = 10", 30)).arrange(DOWN, buff=0.3).shift(UP * 1.4)
        with self.voz("El problema del MSE es que sus unidades son raras: miles de euros al cuadrado, que no significa nada. Por eso se le hace la raíz cuadrada y sale el RMSE, la raíz del error cuadrático medio. Vuelve a estar en miles de euros."):
            self.play(Write(frm[0]))
        with self.voz("Raíz de doscientos ochenta y siete coma cinco: dieciséis coma nueve cinco seis. Raíz de cien: diez."):
            self.play(Write(frm[1]), Write(frm[2]))
        comp = tabla([["", "MAE", "MSE", "RMSE"], ["Modelo A", "10,833", "287,5", "16,956"], ["Modelo B", "10", "100", "10"]],
                     [2.2, 1.8, 1.8, 1.8], 26, 0.55,
                     [[WHITE, VERDE, NARANJA, MORADO], [AZUL, WHITE, WHITE, ROJO], [MORADO, WHITE, WHITE, VERDE]]).shift(DOWN * 0.9)
        with self.voz("Compara. En MAE, A y B casi empatan: diez coma ocho contra diez. Pero en RMSE, A se dispara a casi diecisiete. ¿Por qué? Por el error de cuarenta en V seis, que el cuadrado agranda muchísimo."):
            self.play(FadeIn(comp))
            self.play(Indicate(comp[1][3], color=ROJO))
        with self.voz("Moraleja: el MAE y el RMSE pueden contar historias distintas. Si en tu problema un fallo enorme es un desastre, por ejemplo tasar mal una casa por cuarenta mil euros, mira el RMSE: prefiere a B, que nunca falla por mucho."):
            self.play(Circumscribe(comp[2], color=VERDE))
        self.borrar(s)
        xy = VGroup(T("Otro ejemplo de la práctica", 26, color=AMARILLO, weight=BOLD),
                    T("Modelo X: acierta 5 casas y falla una por 30  →  MAE 5 · RMSE 12,2", 24),
                    T("Modelo Y: falla por 6 en todas  →  MAE 6 · RMSE 6", 24),
                    T("Mejor MAE (X)  pero peor RMSE (X)", 24, color=ROJO)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        if xy.width > 12.8:
            xy.scale_to_fit_width(12.8)
        with self.voz("La práctica te pide un ejemplo así. Modelo X: clava cinco casas y falla una por treinta. Su MAE es treinta entre seis, cinco. Pero su RMSE es la raíz de novecientos entre seis, doce coma dos."):
            self.play(FadeIn(xy[:2], shift=UP))
        with self.voz("Modelo Y: falla por seis en todas. MAE seis y RMSE seis. X gana en MAE y pierde en RMSE."):
            self.play(FadeIn(xy[2:], shift=UP))
        self.borrar(s)
        # baseline y R2
        fb = self.ficha("Baseline (referencia)", "La solución más tonta posible, para comparar. En regresión: decir siempre la media.", "🪜", GRIS).scale(0.85).shift(UP * 1.7)
        with self.voz("¿Y diez mil euros de error es mucho o poco? Para saberlo, comparamos con un baseline: la solución más tonta posible. En regresión, decir siempre la media de los precios."):
            self.play(FadeIn(fb, shift=UP))
        bl = VGroup(T("Media = (150+180+200+220+250+300) ÷ 6 = 216,667", 24),
                    T("Errores: 66,7 · 36,7 · 16,7 · 3,3 · 33,3 · 83,3", 22, color=GRIS),
                    T("MAE del baseline = 240 ÷ 6 = 40", 28, color=AMARILLO, weight=BOLD)).arrange(DOWN, buff=0.22).shift(DOWN * 0.7)
        with self.voz("La media de las seis casas es doscientos dieciséis coma seis seis siete. Si dijéramos eso para todas, nos equivocaríamos de media en cuarenta mil euros."):
            self.play(Write(bl[0]))
            self.play(FadeIn(bl[1]))
            self.play(Write(bl[2]))
        with self.voz("Nuestros modelos fallan por unos diez. O sea, son cuatro veces mejores que no saber nada. Eso sí aporta."):
            self.play(Circumscribe(bl[2], color=VERDE))
        self.borrar(s)
        fr2 = self.ficha("R² (R cuadrado)", "Cuánto mejora el modelo respecto a decir siempre la media. 1 = perfecto · 0 = igual que la media · negativo = peor.", "📐", AZUL).scale(0.85).shift(UP * 1.7)
        with self.voz("Esa idea tiene su propia métrica: R cuadrado. Mide cuánto mejora el modelo respecto a decir siempre la media."):
            self.play(FadeIn(fr2, shift=UP))
        r2 = VGroup(T("R² = 1 − (error² del modelo ÷ error² de decir la media)", 24),
                    T("A: 1 − 1.725 ÷ 14.133 ≈ 0,88      B: 1 − 600 ÷ 14.133 ≈ 0,96", 24, color=AMARILLO)).arrange(DOWN, buff=0.25).shift(DOWN * 0.2)
        esc_r2 = VGroup(T("R² = 1 → perfecto", 22, color=VERDE), T("R² = 0 → como decir la media", 22, color=GRIS),
                        T("R² < 0 → ¡peor que la media!", 22, color=ROJO)).arrange(RIGHT, buff=0.6).shift(DOWN * 1.6)
        if esc_r2.width > 12.8:
            esc_r2.scale_to_fit_width(12.8)
        with self.voz("La cuenta: uno menos el error al cuadrado del modelo dividido entre el error al cuadrado de decir la media. Con tus casas: A sale cero coma ochenta y ocho y B cero coma noventa y seis."):
            self.play(Write(r2[0]))
            self.play(Write(r2[1]))
        with self.voz("R cuadrado igual a uno es perfecto. Igual a cero, el modelo no aporta nada respecto a la media. Y si sale negativo, el modelo es peor que la media: algo va muy mal. Ojo, R cuadrado no tiene unidades y no te dice cuántos euros fallas. Por eso se mira junto al MAE o al RMSE."):
            self.play(LaggedStart(*[FadeIn(e) for e in esc_r2], lag_ratio=0.5), run_time=2.5)
        self.borrar(s)
        cual = tabla([["Métrica", "¿Qué te dice?", "Errores grandes"],
                      ["MAE", "Error medio, en las unidades del problema", "Pesan normal"],
                      ["RMSE", "Error típico, castigando los grandes", "Pesan muchísimo"],
                      ["R²", "Mejora respecto a decir la media", "No da el error"]],
                     [1.5, 6.4, 3.0], 24, 0.7,
                     [[AMARILLO] * 3, [VERDE, WHITE, GRIS], [MORADO, WHITE, ROJO], [AZUL, WHITE, GRIS]]).shift(UP * 0.5)
        with self.voz("Resumen de cuándo usar cada una. MAE: cuando quieres un error fácil de explicar, en euros. RMSE: cuando los errores grandes son especialmente graves. R cuadrado: para saber cuánto mejoras respecto a lo más simple. Lo normal es mirar más de una."):
            self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.2) for f in cual], lag_ratio=0.4), run_time=4)
        self.limpiar()

        # ================= 10. CLUSTERING =================
        s = self.seccion(10, "Clustering: inercia, codo y silhouette")
        fc = self.ficha("Clustering y cluster", "Agrupar datos parecidos sin saber la respuesta. Cada grupo es un cluster. Como ordenar la ropa por montones.", "🍇", MORADO).scale(0.9)
        with self.voz("Último tipo de problema: el clustering. Aquí no hay respuesta correcta: el modelo agrupa los datos que se parecen, como cuando separas la ropa en montones. Cada grupo se llama cluster."):
            self.play(FadeIn(fc, shift=UP))
        self.borrar(s)
        rng = np.random.default_rng(3)
        centros = [np.array([-4.3, 1.2, 0]), np.array([-2.0, -1.0, 0]), np.array([-5.0, -1.2, 0])]
        colc = [AZUL, VERDE, NARANJA]
        nube = VGroup()
        miembros = []
        for c, col in zip(centros, colc):
            for _ in range(9):
                p = c + np.array([rng.normal(0, 0.45), rng.normal(0, 0.4), 0])
                nube.add(Dot(p, radius=0.07, color=col))
                miembros.append((p, c, col))
        cents = VGroup(*[Star(n=5, outer_radius=0.2, color=col, fill_opacity=1).move_to(c) for c, col in zip(centros, colc)])
        with self.voz("Aquí tienes unos puntos agrupados en tres clusters, cada uno con su centro, que se llama centroide: la estrella."):
            self.play(LaggedStart(*[FadeIn(p) for p in nube], lag_ratio=0.03), run_time=2)
            self.play(FadeIn(cents, scale=0.5))
        lineas = VGroup(*[Line(c, p, stroke_width=1.5, color=col, stroke_opacity=0.7) for p, c, col in miembros])
        fi = VGroup(T("Inercia", 30, color=AMARILLO, weight=BOLD),
                    T("Suma de las distancias al cuadrado", 22),
                    T("de cada punto a su centroide.", 22),
                    T("Menos inercia = grupos más apretados.", 22, color=VERDE)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.3, 1.4, 0])
        with self.voz("La inercia es la suma de las distancias al cuadrado de cada punto a su centroide. Son todas estas rayitas. Cuanto menor, más apretados y compactos están los grupos."):
            self.play(Create(lineas), FadeIn(fi), run_time=2.5)
        self.borrar(s)
        axc, decoc = ejes([1, 8, 1], [0, 100, 20], 6, 3.6, "k = número de clusters", "inercia",
                          [(k, str(k)) for k in range(1, 9)], [], LEFT * 1.2 + UP * 0.4)
        valores = [100, 55, 22, 18, 15.5, 13.5, 12, 11]
        curva = VMobject(color=AZUL, stroke_width=4).set_points_as_corners([axc.c2p(k + 1, v) for k, v in enumerate(valores)])
        pts_c = VGroup(*[Dot(axc.c2p(k + 1, v), color=AZUL) for k, v in enumerate(valores)])
        with self.voz("Pero, ¿cuántos clusters hacemos? Ese número se llama k. Si dibujamos la inercia para k igual a uno, dos, tres, y así, sale esta curva. Siempre baja: con más grupos, cada punto queda más cerca de su centro."):
            self.play(Create(axc), FadeIn(decoc))
            self.play(Create(curva), FadeIn(pts_c), run_time=2.5)
        codo = Circle(radius=0.3, color=AMARILLO, stroke_width=4).move_to(axc.c2p(3, 22))
        tcodo = T("el codo: k = 3", 24, color=AMARILLO).next_to(codo, UR, buff=0.2)
        with self.voz("El método del codo: buscamos el punto donde la curva se dobla, como un brazo. A partir de ahí, añadir más clusters mejora cada vez menos. Aquí, en k igual a tres."):
            self.play(Create(codo), Write(tcodo))
        av = T("No elijas k por la\ninercia más baja:\n¡siempre ganaría\nel k más grande!", 22, color=ROJO).move_to([4.4, 0.6, 0])
        with self.voz("Ojo: no elijas el k con menos inercia, porque siempre sería el más grande. Si pones un cluster por cada punto, la inercia es cero, pero eso no sirve para nada."):
            self.play(FadeIn(av))
        self.borrar(s)
        self.play(FadeIn(nube), FadeIn(cents))
        yo = miembros[4][0]
        marca_yo = Circle(radius=0.16, color=WHITE, stroke_width=3).move_to(yo)
        prop = [m[0] for m in miembros[:9] if not np.allclose(m[0], yo)]
        veci = [m[0] for m in miembros[18:27]]
        la = VGroup(*[Line(yo, q, stroke_width=2, color=VERDE) for q in prop])
        lb = VGroup(*[DashedLine(yo, q, stroke_width=2, color=ROJO) for q in veci])
        fs = VGroup(T("Silhouette", 30, color=AMARILLO, weight=BOLD),
                    T("Cohesión: ¿cerca de los de mi grupo?", 22, color=VERDE),
                    T("Separación: ¿lejos del grupo vecino?", 22, color=ROJO)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([3.0, 2.0, 0])
        with self.voz("La otra métrica de clustering es la silhouette, que significa silueta. Mira dos cosas para cada punto. Cohesión: lo cerca que está de los de su propio grupo."):
            self.play(Create(marca_yo), FadeIn(fs[:2]))
            self.play(Create(la), run_time=1.5)
        with self.voz("Y separación: lo lejos que está del grupo vecino más cercano. Lo ideal: muy cerca de los suyos y muy lejos de los demás. Como en una fiesta: estás con tu grupo de amigos, y los otros grupos están en otra punta."):
            self.play(FadeIn(fs[2]))
            self.play(Create(lb), run_time=1.5)
        rango = VGroup(T("≈ 1 → grupos bien definidos y separados", 22, color=VERDE),
                       T("≈ 0 → grupos solapados", 22, color=GRIS),
                       T("< 0 → puntos que estarían mejor en otro grupo", 22, color=ROJO)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([3.0, -0.2, 0])
        with self.voz("La puntuación va de menos uno a uno. Cerca de uno: grupos bien definidos y separados. Cerca de cero: grupos que se pisan. Y negativa: hay puntos que estarían mejor en otro grupo."):
            self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rango], lag_ratio=0.5), run_time=2.5)
        dom = T("Sirve para comparar soluciones, pero\nhay que saber del tema para validarlas.", 20, color=AMARILLO).move_to([3.0, -1.6, 0])
        with self.voz("La silhouette ayuda a comparar distintas formas de agrupar. Pero al final, alguien que entienda del tema tiene que mirar si esos grupos tienen sentido."):
            self.play(FadeIn(dom))
        self.limpiar()

        # ================= RESUMEN =================
        tit, filas = self.resumen([
            "Matriz de confusión: TP y TN aciertos · FP falsa alarma · FN se escapa",
            "Accuracy = aciertos ÷ total. ¡Engaña con desbalanceo! (hospital: 98 % sin cazar a nadie)",
            "Precision = TP ÷ (TP+FP) · Recall = TP ÷ (TP+FN) · F1 = media armónica",
            "Fraude a 0,5: Acc 0,583 · Prec 0,5 · Rec 0,6 · F1 0,545",
            "Bajar umbral → más recall y más FP. Con FN 1.000 € y FP 50 € gana 0,3 (1.250 €)",
            "ROC-AUC: 0,5 = azar, 1 = perfecto. Con pocos positivos, mira Precision-Recall",
            "Multiclase: macro (todas igual), weighted (por tamaño), micro (= accuracy)",
            "Viviendas: A MAE 10,833 · RMSE 16,956 / B MAE 10 · RMSE 10. V6 = 93 %",
            "R² compara con decir la media (baseline MAE 40)",
            "Clustering: inercia + método del codo, y silhouette de −1 a 1",
        ])
        with self.voz("Resumen de lo que tienes que saber. La matriz de confusión separa aciertos, falsas alarmas y fraudes que se escapan. La accuracy es fácil, pero engaña con clases desbalanceadas, como el hospital."):
            self.play(Write(tit))
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:2]], lag_ratio=0.4))
        with self.voz("Precision: cuando digo fraude, ¿acierto? Recall: de los fraudes, ¿cuántos encuentro? Y F1 los junta con la media armónica. En tu ejercicio, con umbral cero coma cinco: cero coma cinco ocho tres, cero coma cinco, cero coma seis y cero coma cinco cuatro cinco."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[2:4]], lag_ratio=0.4))
        with self.voz("El umbral se elige contando lo que cuesta cada error: con tus números gana cero coma tres. Las curvas ROC y Precision-Recall prueban todos los umbrales. Y con varias clases, macro, weighted o micro."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[4:7]], lag_ratio=0.4))
        with self.voz("En regresión, MAE, RMSE y R cuadrado; el RMSE castiga los errores grandes, como el de V seis. Y en clustering, inercia con el codo, y silhouette."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[7:]], lag_ratio=0.4))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("💪", 120), T("¡Ya sabes poner nota a un modelo!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Con esto puedes hacer los ejercicios uno, dos y cuatro de la práctica de evaluación. Si alguna cuenta no te ha quedado clara, vuelve a esa parte del vídeo. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
