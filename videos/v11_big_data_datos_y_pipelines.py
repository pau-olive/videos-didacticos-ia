from base import *


def codigo(lineas, size=24, t2c=None):
    filas = VGroup(*[Text(l if l else " ", font=MONO, font_size=size, color="#e2e8f0", t2c=t2c or {}) for l in lineas])
    filas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    caja = RoundedRectangle(corner_radius=0.2, width=filas.width + 0.6, height=filas.height + 0.5,
                            fill_color="#020617", fill_opacity=1, stroke_color=GRIS, stroke_width=1.5).move_to(filas)
    return VGroup(caja, filas)


def marca(fila, color=AMARILLO):
    return SurroundingRectangle(fila, color=color, buff=0.08, stroke_width=3)


def texto_celda(texto, w, size=24, color=WHITE):
    t = T(texto if texto else "x", size, color=color)
    if not texto:
        t.set_opacity(0)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    return t


def celda(texto, w, h=0.55, size=24, color=WHITE, fill="#1e293b"):
    r = Rectangle(width=w, height=h, stroke_color="#475569", stroke_width=1.5, fill_color=fill, fill_opacity=1)
    return VGroup(r, texto_celda(texto, w, size, color).move_to(r))


def tabla(filas, anchos, h=0.55, size=24):
    g = VGroup()
    for i, fila in enumerate(filas):
        g.add(VGroup(*[celda(v, w, h, size, AMARILLO if i == 0 else WHITE, "#334155" if i == 0 else "#1e293b")
                       for v, w in zip(fila, anchos)]).arrange(RIGHT, buff=0))
    return g.arrange(DOWN, buff=0)


def nuevo_texto(c, texto, color=VERDE, size=24):
    """Animación: cambia el texto de una celda."""
    return Transform(c[1], texto_celda(texto, c[0].width, size, color).move_to(c[0]))


def caja(texto, color=AZUL, w=2.4, h=1.1, size=26, emoji=None):
    r = RoundedRectangle(corner_radius=0.2, width=w, height=h, stroke_color=color, fill_color="#1e293b",
                         fill_opacity=1, stroke_width=3)
    lin = texto.split("\n")
    t = VGroup(*[T(l, size, color=color if i == 0 else WHITE, weight=BOLD if i == 0 else NORMAL) for i, l in enumerate(lin)]).arrange(DOWN, buff=0.08)
    if emoji:
        t = VGroup(E(emoji, 40), t).arrange(RIGHT, buff=0.15)
    if t.width > w - 0.25:
        t.scale_to_fit_width(w - 0.25)
    if t.height > h - 0.2:
        t.scale_to_fit_height(h - 0.2)
    t.move_to(r)
    return VGroup(r, t)


class Video(Clase):
    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("MP4 · Sistemes de Big Data  ·  Vídeo de repaso", "Big Data: datos sucios, calidad y pipelines", "🗄️")
        self.decir("Hola Pau. En este vídeo vamos a ver, desde cero, qué es el Big Data, cómo se limpian los datos sucios y cómo se monta un pipeline.")
        self.decir("Tranquilo: cada palabra técnica la vamos a explicar con un ejemplo de la vida normal.")
        self.limpiar()

        mapa = self.lista([
            ("🏔️", "1. ¿Qué es Big Data? Las 5 V"),
            ("🐢", "2. Complejidad y escala: cuando un ordenador no puede"),
            ("🗃️", "3. Tipos de datos"),
            ("🧹", "4. Datos sucios y cómo limpiarlos"),
            ("✅", "5. Calidad de datos y documentar"),
            ("🏭", "6. El pipeline: ETL y ELT"),
            ("🏛️", "7. Dónde se guardan: warehouse, lake, CSV y Parquet"),
            ("🚨", "8. El caso «Crisis en ShopData»"),
        ], size=28, buff=0.26)
        with self.voz("Este es el plan. Ocho pasos, de lo más fácil a lo más complicado. Vamos uno por uno."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.15), run_time=3)
        self.limpiar()

        # ---------------- 1. BIG DATA Y LAS 5 V ----------------
        s = self.seccion(1, "¿Qué es Big Data? Las 5 V")
        hoja = E("📄", 90)
        cont = T("1.000 filas", 34, color=AMARILLO).next_to(hoja, DOWN, buff=0.3)
        with self.voz("Big Data significa, literalmente, datos grandes. Imagina una hoja de Excel con mil filas. Eso lo maneja cualquiera."):
            self.play(FadeIn(hoja, scale=0.5), Write(cont))
        pared = VGroup(*[E("📄", 40) for _ in range(60)]).arrange_in_grid(5, 12, buff=0.25).move_to(UP * 0.5)
        cont2 = T("1.000.000.000 filas", 38, color=ROJO, weight=BOLD).next_to(pared, DOWN, buff=0.4)
        with self.voz("Ahora imagina mil millones de filas. Excel se rinde a partir de un millón. Y una tienda online grande puede generar millones de filas en un solo día."):
            self.play(ReplacementTransform(hoja, pared), Transform(cont, cont2), run_time=2.5)
        self.limpiar()
        f = self.ficha("Big Data", "Datos tan grandes, tan rápidos o tan variados que un ordenador normal y un Excel no pueden con ellos.", "🏔️", AZUL)
        with self.voz("Así que Big Data son datos tan grandes, tan rápidos o tan variados, que las herramientas normales no pueden con ellos. Para describirlos se usan las cinco uves."):
            self.play(FadeIn(f, shift=UP))
        self.limpiar(0.4)

        slots = [LEFT * 5.2, LEFT * 2.6, ORIGIN, RIGHT * 2.6, RIGHT * 5.2]
        vs = [("📦", "Volumen", AZUL), ("⚡", "Velocidad", AMARILLO), ("🎨", "Variedad", MORADO), ("🔍", "Veracidad", NARANJA), ("💰", "Valor", VERDE)]
        insignias = [VGroup(E(e, 60), T(n, 30, color=c, weight=BOLD)).arrange(DOWN, buff=0.15) for e, n, c in vs]
        for ins, p in zip(insignias, slots):
            ins.generate_target()
            ins.target.scale(0.8).move_to(p + UP * 2.35)
        # Volumen
        caja_v = Square(0.5, color=AZUL, fill_color=AZUL, fill_opacity=0.5).move_to(DOWN * 0.4)
        tv = T("MB → GB → TB", 30, color=AZUL).move_to(DOWN * 2.15)
        insignias[0].move_to(LEFT * 4.5 + DOWN * 0.6)
        with self.voz("Volumen: la cantidad. Muchísimos datos. Se miden en gigas y en teras. Un tera son mil gigas: unas doscientas cincuenta mil fotos del móvil."):
            self.play(FadeIn(insignias[0]), FadeIn(caja_v))
            self.play(caja_v.animate.scale(5), Write(tv), run_time=2)
        with self.voz("Volumen es la primera uve."):
            self.play(FadeOut(caja_v), FadeOut(tv), MoveToTarget(insignias[0]))
        # Velocidad
        insignias[1].move_to(LEFT * 4.5 + DOWN * 0.6)
        puntos = VGroup(*[Dot(radius=0.08, color=AMARILLO).move_to(LEFT * 2.5 + DOWN * (0.6 + np.random.uniform(-1.2, 1.2))) for _ in range(30)])
        with self.voz("Velocidad: los datos llegan muy deprisa, sin parar. Por ejemplo, los clics de una web o un sensor que manda un dato cada segundo. Es lo que llamamos tiempo real."):
            self.play(FadeIn(insignias[1]))
            self.play(LaggedStart(*[p.animate.shift(RIGHT * 8.5).set_opacity(0) for p in puntos], lag_ratio=0.08), run_time=3)
            self.play(MoveToTarget(insignias[1]))
        # Variedad
        insignias[2].move_to(LEFT * 4.5 + DOWN * 0.6)
        tipos = VGroup(E("🗃️", 60), T("{ }", 50, color=MORADO), E("📝", 60), E("🖼️", 60), E("🎵", 60)).arrange(RIGHT, buff=0.6).move_to(RIGHT * 1.3 + DOWN * 0.6)
        with self.voz("Variedad: los datos vienen en formas muy distintas. Tablas, ficheros JSON, textos, fotos, audios..."):
            self.play(FadeIn(insignias[2]))
            self.play(LaggedStart(*[FadeIn(t, scale=0.5) for t in tipos], lag_ratio=0.3), run_time=2)
        with self.voz("Y hay que saber trabajar con todos."):
            self.play(FadeOut(tipos), MoveToTarget(insignias[2]))
        # Veracidad
        insignias[3].move_to(LEFT * 4.5 + DOWN * 0.6)
        dato = T("edad: 250 años", 40).move_to(RIGHT * 1.3 + DOWN * 0.6)
        cruz = Cross(dato, stroke_color=ROJO, stroke_width=6)
        q = T("¿Me puedo fiar?", 30, color=NARANJA).next_to(dato, DOWN, buff=0.4)
        with self.voz("Veracidad: ¿los datos son verdad? Si un cliente tiene doscientos cincuenta años, algo falla. Datos malos dan conclusiones malas."):
            self.play(FadeIn(insignias[3]), Write(dato))
            self.play(Create(cruz), Write(q))
            self.play(FadeOut(dato), FadeOut(cruz), FadeOut(q), MoveToTarget(insignias[3]))
        # Valor
        insignias[4].move_to(LEFT * 4.5 + DOWN * 0.6)
        cadena = VGroup(T("datos", 34), T("→", 40, color=GRIS), E("📈", 60), T("→", 40, color=GRIS), T("decisión", 34, color=VERDE), T("→", 40, color=GRIS), E("💶", 60)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 1.3 + DOWN * 0.6)
        with self.voz("Y Valor: los datos solo sirven si sacamos algo útil. Por ejemplo, descubrir qué producto se vende más y tomar una buena decisión con eso."):
            self.play(FadeIn(insignias[4]))
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in cadena], lag_ratio=0.3), run_time=2.5)
            self.play(FadeOut(cadena), MoveToTarget(insignias[4]))
        truco = T("Volumen · Velocidad · Variedad · Veracidad · Valor", 32, color=AMARILLO).move_to(DOWN * 0.5)
        with self.voz("Ahí las tienes: las cinco uves del Big Data. Volumen, velocidad, variedad, veracidad y valor."):
            self.play(Write(truco), *[Indicate(i) for i in insignias], run_time=2.5)
        self.limpiar()

        # ---------------- 2. COMPLEJIDAD Y ESCALA ----------------
        s = self.seccion(2, "Complejidad y escala")
        self.decir("Ahora una idea muy importante: la escala. Un programa que va bien con mil filas puede tardar años con mil millones. Vamos a ver por qué.")
        clientes = VGroup(*[VGroup(Square(0.75, color=AZUL, fill_color="#1e293b", fill_opacity=1), T(n, 22)) for n in "ABCDEFGH"]).arrange(RIGHT, buff=0.25).move_to(UP * 1.2)
        for c in clientes:
            c[1].move_to(c[0])
        tit = T("Tarea: buscar clientes repetidos", 30, color=AMARILLO).next_to(clientes, UP, buff=0.4)
        with self.voz("La tarea: buscar clientes repetidos en una lista. Hay dos formas de hacerlo."):
            self.play(Write(tit), LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in clientes], lag_ratio=0.1))
        flecha = Arrow(UP * 0.5, DOWN * 0.3, color=VERDE, buff=0).next_to(clientes[0], DOWN, buff=0.1)
        pasos = T("pasos: 0", 30, color=VERDE).move_to(DOWN * 2.0 + LEFT * 3.5)
        with self.voz("Forma uno: pasas una sola vez por la lista y vas apuntando en una libreta los que ya has visto. Ocho clientes, ocho pasos. Si tienes el doble de clientes, tardas el doble."):
            self.play(GrowArrow(flecha), FadeIn(pasos))
            for i in range(1, 8):
                self.play(flecha.animate.next_to(clientes[i], DOWN, buff=0.1),
                          Transform(pasos, T(f"pasos: {i + 1}", 30, color=VERDE).move_to(pasos)), run_time=0.35)
        self.play(FadeOut(flecha))
        lineas = VGroup()
        for i in range(8):
            for j in range(i + 1, 8):
                lineas.add(ArcBetweenPoints(clientes[i].get_bottom(), clientes[j].get_bottom(), angle=PI * 0.6, color=ROJO, stroke_width=2))
        pasos2 = T("pasos: 8 × 8 = 64", 30, color=ROJO).move_to(DOWN * 2.0 + RIGHT * 3.5)
        with self.voz("Forma dos: comparas cada cliente con todos los demás, como en una fiesta donde todo el mundo se da la mano con todo el mundo. Ocho clientes, unos sesenta y cuatro pasos."):
            self.play(LaggedStart(*[Create(l) for l in lineas], lag_ratio=0.08), run_time=3)
            self.play(Write(pasos2))
        self.limpiar()
        fo = self.ficha("Notación O grande", "Una forma de decir cómo crece el trabajo cuando crecen los datos. O(n): crece igual que los datos. O(n²): se dispara.", "📈", MORADO)
        with self.voz("Para hablar de esto se usa la notación O grande. O de n significa que el trabajo crece igual que los datos. O de n al cuadrado significa que crece muchísimo más rápido."):
            self.play(FadeIn(fo, shift=UP))
        self.limpiar()
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 100, 25], x_length=8, y_length=4.2, tips=False,
                  axis_config={"color": GRIS}).shift(DOWN * 0.3 + LEFT * 0.8)
        xl = T("cantidad de datos (n) →", 22, color=GRIS).next_to(ax, DOWN, buff=0.1)
        yl = T("trabajo", 22, color=GRIS).next_to(ax, LEFT, buff=0.1)
        n = ValueTracker(0.01)
        c1 = always_redraw(lambda: ax.plot(lambda x: x, x_range=[0, n.get_value()], color=VERDE, stroke_width=5))
        c2 = always_redraw(lambda: ax.plot(lambda x: x * x, x_range=[0, min(n.get_value(), 10)], color=ROJO, stroke_width=5))
        l1 = always_redraw(lambda: T("O(n)", 26, color=VERDE).next_to(ax.c2p(n.get_value(), n.get_value()), RIGHT, buff=0.15))
        l2 = always_redraw(lambda: T("O(n²)", 26, color=ROJO).next_to(ax.c2p(n.get_value(), n.get_value() ** 2), LEFT, buff=0.15))
        with self.voz("Míralo en un gráfico. Abajo, la cantidad de datos. Arriba, el trabajo. La línea verde, O de n, sube tranquila. La roja, O de n al cuadrado, sale disparada hacia arriba."):
            self.play(Create(ax), FadeIn(xl), FadeIn(yl))
            self.add(c1, c2, l1, l2)
            self.play(n.animate.set_value(10), run_time=5, rate_func=linear)
        self.limpiar()

        # carrera
        meta = Line(UP * 2.2, DOWN * 1.8, color=WHITE).shift(RIGHT * 4.6)
        bandera = E("🏁", 50).next_to(meta, UP, buff=0.05)
        carril1 = Line(LEFT * 5, RIGHT * 4.6, color=GRIS, stroke_width=2).shift(UP * 1.1)
        carril2 = carril1.copy().shift(DOWN * 2.2)
        conejo = E("🐇", 70).move_to(LEFT * 4.4 + UP * 1.5)
        tortuga = E("🐢", 70).move_to(LEFT * 4.4 + DOWN * 0.7)
        e1 = T("O(n)", 28, color=VERDE).next_to(conejo, LEFT, buff=0.15)
        e2 = T("O(n²)", 28, color=ROJO).next_to(tortuga, LEFT, buff=0.15)
        tn = T("Un millón de filas · el ordenador hace mil millones de pasos por segundo", 24, color=AMARILLO).to_edge(UP, buff=0.9)
        if tn.width > 12.5:
            tn.scale_to_fit_width(12.5)
        with self.voz("Ahora, una carrera con un millón de filas. El ordenador hace mil millones de pasos por segundo."):
            self.play(FadeIn(VGroup(carril1, carril2, meta, bandera, conejo, tortuga, e1, e2)), Write(tn))
        r1 = T("0,001 segundos", 28, color=VERDE).next_to(carril1, DOWN, buff=0.15).shift(RIGHT * 2)
        r2 = T("≈ 17 minutos", 28, color=ROJO).next_to(carril2, DOWN, buff=0.15).shift(RIGHT * 2)
        with self.voz("O de n: una milésima de segundo. Ni lo notas. O de n al cuadrado: un millón por un millón son un billón de pasos. Unos diecisiete minutos."):
            self.play(conejo.animate.move_to(RIGHT * 4 + UP * 1.5), run_time=0.6)
            self.play(Write(r1))
            self.play(tortuga.animate.shift(RIGHT * 2.5), run_time=3, rate_func=linear)
            self.play(Write(r2))
        tn2 = T("Mil millones de filas", 30, color=AMARILLO).move_to(tn)
        r1b = T("1 segundo", 28, color=VERDE).move_to(r1)
        r2b = T("≈ 32 AÑOS", 32, color=ROJO, weight=BOLD).move_to(r2)
        with self.voz("¿Y con mil millones de filas? O de n: un segundo. O de n al cuadrado: ¡unos treinta y dos años! Por eso, en Big Data, elegir bien cómo se hacen las cosas es vital."):
            self.play(Transform(tn, tn2), Transform(r1, r1b), Transform(r2, r2b))
            self.play(Wiggle(tortuga), run_time=1.5)
        self.limpiar()

        # no cabe -> distribuir
        portatil = E("💻", 110).shift(LEFT * 1 + DOWN * 0.2)
        ram_borde = Rectangle(width=3, height=0.4, color=GRIS).next_to(portatil, DOWN, buff=0.4)
        ram = Rectangle(width=0.01, height=0.4, fill_color=VERDE, fill_opacity=0.9, stroke_width=0).align_to(ram_borde, LEFT).align_to(ram_borde, DOWN)
        tram = T("memoria (RAM): 16 GB", 24, color=GRIS).next_to(ram_borde, DOWN, buff=0.15)
        bloque = VGroup(Square(2.0, color=NARANJA, fill_color=NARANJA, fill_opacity=0.4), T("2 TB\nde datos", 28)).shift(LEFT * 5)
        with self.voz("Y hay otro problema: a veces los datos ni siquiera caben en el ordenador. Este portátil tiene dieciséis gigas de memoria. Y queremos meterle dos teras de datos."):
            self.play(FadeIn(portatil), Create(ram_borde), FadeIn(ram), FadeIn(tram), FadeIn(bloque))
        ram2 = Rectangle(width=3, height=0.4, fill_color=ROJO, fill_opacity=0.9, stroke_width=0).move_to(ram_borde)
        nocabe = T("¡No cabe!", 40, color=ROJO, weight=BOLD).next_to(portatil, UP, buff=0.3)
        with self.voz("Dos teras son unas ciento veinticinco veces más que su memoria. La memoria se llena y el ordenador se atasca."):
            self.play(bloque.animate.next_to(portatil, LEFT, buff=0.2), Transform(ram, ram2), run_time=2)
            self.play(Wiggle(portatil), Write(nocabe))
        self.limpiar()
        fr = self.ficha("Memoria RAM", "La mesa de trabajo del ordenador: donde pone los datos que está usando ahora. Si no caben en la mesa, se atasca.", "🧠", NARANJA)
        with self.voz("La memoria RAM es como la mesa de trabajo del ordenador. Ahí pone lo que está usando en este momento. Si los papeles no caben en la mesa, no puede trabajar bien."):
            self.play(FadeIn(fr, shift=UP))
        self.limpiar()
        grande = VGroup(*[Square(1.0, color=NARANJA, fill_color=NARANJA, fill_opacity=0.4) for _ in range(4)]).arrange_in_grid(2, 2, buff=0).shift(LEFT * 4.8 + UP * 0.3)
        tg = T("2 TB", 30).move_to(grande)
        pcs = VGroup(*[E("🖥️", 70) for _ in range(4)]).arrange_in_grid(2, 2, buff=(1.6, 1.0)).shift(RIGHT * 1.5 + UP * 0.6)
        with self.voz("¿La solución? No buscar un ordenador gigante, sino repartir. Partimos los datos en trozos, y cada trozo se lo damos a un ordenador distinto."):
            self.play(FadeIn(grande), FadeIn(tg), LaggedStart(*[FadeIn(p) for p in pcs], lag_ratio=0.2))
            self.play(FadeOut(tg), *[grande[i].animate.scale(0.6).next_to(pcs[i], LEFT, buff=0.15) for i in range(4)], run_time=2)
        barras = VGroup()
        for p in pcs:
            b = Rectangle(width=1.4, height=0.18, color=GRIS).next_to(p, DOWN, buff=0.15)
            barras.add(b)
        llenos = VGroup(*[Rectangle(width=1.4, height=0.18, fill_color=VERDE, fill_opacity=1, stroke_width=0).move_to(b) for b in barras])
        with self.voz("Los cuatro trabajan a la vez, en paralelo. Como corregir mil exámenes: tú solo tardarías días, pero entre diez profesores, cada uno con cien, acabáis en una tarde."):
            self.play(FadeIn(barras))
            self.play(*[GrowFromEdge(l, LEFT) for l in llenos], run_time=2.5)
        resultado = VGroup(E("📊", 70), T("resultado", 24, color=VERDE)).arrange(DOWN).shift(RIGHT * 5.4 + UP * 0.3)
        fls = VGroup(*[Arrow(p.get_right(), resultado.get_left(), buff=0.25, color=VERDE, stroke_width=3) for p in pcs])
        with self.voz("Al final se juntan los resultados de todos."):
            self.play(*[GrowArrow(a) for a in fls], FadeIn(resultado))
        self.limpiar()
        f1 = self.ficha("Procesamiento distribuido", "Repartir los datos y el trabajo entre muchos ordenadores que trabajan a la vez.", "🍕", AZUL).shift(UP * 1.6)
        f2 = self.ficha("Cluster", "Un equipo de ordenadores conectados que trabajan juntos como si fueran uno solo.", "🖥️", VERDE).shift(DOWN * 1.4)
        with self.voz("Esto se llama procesamiento distribuido. Es como repartir una pizza: cada uno se come su trozo, y se acaba mucho antes."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y el grupo de ordenadores que trabaja junto se llama cluster. La herramienta más famosa para esto es Spark, que verás en el siguiente vídeo."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 3. TIPOS DE DATOS ----------------
        s = self.seccion(3, "Tipos de datos")
        xs = [-4.3, 0, 4.3]
        t_est = tabla([["id", "ciudad", "€"], ["1", "Lleida", "20"], ["2", "Vic", "35"], ["3", "Reus", "12"]], [0.6, 1.3, 0.8], h=0.45, size=20)
        json = codigo(['{"id": 7,', ' "nombre": "Ana",', ' "gustos": ["cine",', '            "pádel"]}'], 18)
        noest = VGroup(VGroup(E("🖼️", 60), E("🎵", 60)).arrange(RIGHT, buff=0.3), VGroup(E("📝", 60), E("💬", 60)).arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.3)
        cols = [t_est, json, noest]
        titulos = [("Estructurados", AZUL), ("Semiestructurados", MORADO), ("No estructurados", NARANJA)]
        tt = VGroup()
        for x, c, (n_, col) in zip(xs, cols, titulos):
            c.move_to(RIGHT * x + UP * 0.2)
            tt.add(T(n_, 28, color=col, weight=BOLD).move_to(RIGHT * x + UP * 2.2))
        armarios = VGroup(*[T(a, 22, color=GRIS).move_to(RIGHT * x + DOWN * 1.8) for a, x in zip(["armario con cajones\netiquetados", "mochila con\nbolsillos", "cajón desastre"], xs)])
        with self.voz("Los datos se dividen en tres tipos. Estructurados: tablas perfectas, con filas y columnas fijas, como una base de datos SQL. Es como un armario con cajones etiquetados."):
            self.play(Write(tt[0]), FadeIn(t_est), FadeIn(armarios[0]))
        with self.voz("Semiestructurados: tienen algo de orden, con etiquetas, pero cada registro puede traer cosas distintas. Por ejemplo, el formato JSON. Es como una mochila con bolsillos."):
            self.play(Write(tt[1]), FadeIn(json), FadeIn(armarios[1]))
        with self.voz("Y no estructurados: fotos, audios, textos libres, comentarios. No hay filas ni columnas. Es el cajón desastre. Y es la mayoría de los datos del mundo."):
            self.play(Write(tt[2]), LaggedStart(*[FadeIn(e, scale=0.5) for e in noest], lag_ratio=0.3), FadeIn(armarios[2]))
        self.limpiar()
        f1 = self.ficha("CSV", "Una tabla guardada como texto: cada fila en una línea y las columnas separadas por comas.", "📄", AZUL).shift(UP * 1.6)
        f2 = self.ficha("JSON", "Texto con parejas «nombre: valor» entre llaves. Es lo que te devuelven casi todas las webs y APIs.", "🎒", MORADO).shift(DOWN * 1.4)
        with self.voz("Dos formatos que vas a usar mucho. CSV: una tabla escrita como texto, con las columnas separadas por comas. Se abre hasta con el bloc de notas."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y JSON: texto con parejas de nombre y valor, entre llaves. Por ejemplo: nombre, Ana. Es el idioma en el que se hablan las webs."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 4. DATOS SUCIOS ----------------
        s = self.seccion(4, "Datos sucios y cómo limpiarlos")
        filas = [["id", "ciudad", "fecha", "precio"],
                 ["1", "Barcelona", "2026-02-01", "19.99"],
                 ["2", "  BCN", "01/02/26", "\"25\""],
                 ["3", "barcelona", "2026-02-03", "-5"],
                 ["2", "  BCN", "01/02/26", "\"25\""],
                 ["4", "", "2026-02-04", "9999"],
                 ["5", "Madrid", "5 feb 2026", "12.50"]]
        tb = tabla(filas, [0.9, 2.3, 2.5, 1.6], h=0.56, size=24).move_to(LEFT * 2.3 + UP * 0.45)
        with self.voz("Esta es una tabla de ventas de una tienda. Parece normal, pero está llena de trampas. Vamos a hacer de detectives y a limpiarla paso a paso."):
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.1) for f in tb], lag_ratio=0.15), run_time=2.5)

        def etiqueta(texto, emoji, color, fila):
            g = VGroup(E(emoji, 40), T(texto, 26, color=color, weight=BOLD)).arrange(RIGHT, buff=0.15)
            return g.next_to(tb, RIGHT, buff=0.3).match_y(fila)

        def ficha_abajo(*a):
            return self.ficha(*a).scale(0.68).to_edge(DOWN, buff=1.35)

        # nulos
        cnull = tb[5][1]
        e_null = etiqueta("Nulo", "🕳️", ROJO, tb[5])
        with self.voz("Primera trampa: un hueco. A la venta cuatro le falta la ciudad. A esto se le llama valor nulo, o valor ausente."):
            self.play(cnull[0].animate.set_fill(ROJO, opacity=0.45), FadeIn(e_null, shift=LEFT * 0.2))
        fn = ficha_abajo("Valor nulo (NaN)", "Un dato que falta: una casilla vacía. En Pandas aparece como NaN, que significa «no es un número».", "🕳️", ROJO)
        with self.voz("En Pandas lo verás escrito como NaN. ¿Qué hacemos con él? Depende. Si podemos saber la ciudad por otra tabla, la rellenamos. Si no, ponemos desconocida, o quitamos la fila."):
            self.play(FadeIn(fn, shift=UP))
        self.play(FadeOut(fn))
        with self.voz("Lo importante: pensar por qué falta antes de borrar nada."):
            self.play(nuevo_texto(cnull, "Desconocida", AMARILLO), cnull[0].animate.set_fill("#1e293b", opacity=1))
        # duplicados
        e_dup = etiqueta("Duplicado", "👯", NARANJA, tb[4])
        with self.voz("Segunda trampa: la venta número dos aparece dos veces. Es un duplicado. Si no lo quitamos, contaremos esa venta doble y nos inventaremos dinero."):
            self.play(FadeOut(e_null), *[c[0].animate.set_fill(NARANJA, opacity=0.4) for c in [*tb[2], *tb[4]]], FadeIn(e_dup, shift=LEFT * 0.2))
        with self.voz("Así que borramos la copia, y la tabla sube."):
            self.play(FadeOut(tb[4]), FadeOut(e_dup))
            self.play(tb[5].animate.shift(UP * 0.56), tb[6].animate.shift(UP * 0.56), *[c[0].animate.set_fill("#1e293b", opacity=1) for c in tb[2]])
        tb.remove(tb[4])
        # fechas
        cf = [tb[2][2], tb[5][2]]
        e_f = etiqueta("Formatos", "📅", AMARILLO, tb[3])
        with self.voz("Tercera trampa: las fechas están escritas de tres maneras distintas. Y esta, cero uno barra cero dos, ¿es el uno de febrero o el dos de enero? En España ponemos primero el día; en Estados Unidos, el mes."):
            self.play(*[c[0].animate.set_fill(AMARILLO, opacity=0.35) for c in cf], FadeIn(e_f, shift=LEFT * 0.2))
        ff = ficha_abajo("Formato estándar (ISO)", "Ponerse de acuerdo en una sola forma de escribir. Fechas: año-mes-día, como 2026-02-01.", "📅", AMARILLO)
        with self.voz("La solución es elegir un único formato para todas. El estándar es año, guion, mes, guion, día. Así todo el mundo lo lee igual y se puede ordenar bien."):
            self.play(FadeIn(ff, shift=UP))
        self.play(FadeOut(ff))
        self.play(nuevo_texto(cf[0], "2026-02-01"), nuevo_texto(cf[1], "2026-02-05"), *[c[0].animate.set_fill("#1e293b", opacity=1) for c in cf], FadeOut(e_f))
        # BCN vs Barcelona
        cc = [tb[2][1], tb[3][1]]
        e_c = etiqueta("Mismo sitio", "🏙️", AZUL, tb[2])
        with self.voz("Cuarta trampa: Barcelona, B C N con espacios delante, y barcelona en minúscula. Para nosotros es la misma ciudad. Para el ordenador, son tres ciudades distintas."):
            self.play(*[c[0].animate.set_fill(AZUL, opacity=0.35) for c in [tb[1][1], *cc]], FadeIn(e_c, shift=LEFT * 0.2))
        fno = ficha_abajo("Normalizar", "Hacer que lo que es lo mismo se escriba igual: quitar espacios, mismas mayúsculas, BCN → Barcelona.", "🧽", AZUL)
        with self.voz("Arreglar esto se llama normalizar: quitar espacios sobrantes, poner las mayúsculas igual, y traducir las abreviaturas."):
            self.play(FadeIn(fno, shift=UP))
        self.play(FadeOut(fno))
        self.play(*[nuevo_texto(c, "Barcelona") for c in cc], *[c[0].animate.set_fill("#1e293b", opacity=1) for c in [tb[1][1], *cc]], FadeOut(e_c))
        # tipos
        ct = tb[2][3]
        e_t = etiqueta("Texto, no número", "🔤", MORADO, tb[2])
        with self.voz("Quinta trampa: este veinticinco está entre comillas. Está guardado como texto, no como número. Y con texto no se puede sumar."):
            self.play(ct[0].animate.set_fill(MORADO, opacity=0.4), FadeIn(e_t, shift=LEFT * 0.2))
        fti = ficha_abajo("Tipo de dato", "Qué clase de cosa es un dato: número, texto, fecha, verdadero o falso. Cada columna debe tener su tipo.", "🔢", MORADO)
        with self.voz("A esto se le llama el tipo de dato: número, texto, fecha... Pasa mucho con cantidades como doscientos cincuenta gramos o un kilo: hay que pasarlo todo a número y a la misma unidad."):
            self.play(FadeIn(fti, shift=UP))
        self.play(FadeOut(fti))
        self.play(nuevo_texto(ct, "25.00"), ct[0].animate.set_fill("#1e293b", opacity=1), FadeOut(e_t))
        # outliers
        cneg, cbig = tb[3][3], tb[4][3]
        e_o = etiqueta("¿Imposible?", "🚩", ROJO, tb[3])
        e_o2 = etiqueta("¿Raro?", "🤔", NARANJA, tb[4])
        with self.voz("Y la última: un precio de menos cinco euros. Eso es imposible. Y un precio de nueve mil novecientos noventa y nueve, cuando los demás valen veinte. Muy raro."):
            self.play(cneg[0].animate.set_fill(ROJO, opacity=0.45), FadeIn(e_o, shift=LEFT * 0.2))
            self.play(cbig[0].animate.set_fill(NARANJA, opacity=0.45), FadeIn(e_o2, shift=LEFT * 0.2))
        fo = ficha_abajo("Outlier (valor atípico)", "Un valor muy alejado de los demás. Puede ser un error o algo real pero raro: hay que investigarlo.", "🚩", ROJO)
        with self.voz("Un valor muy alejado del resto se llama outlier, o valor atípico. Puede ser un error al teclear, o algo real pero raro. No se borra a lo loco: se investiga."):
            self.play(FadeIn(fo, shift=UP))
        self.play(FadeOut(fo))
        with self.voz("El negativo es imposible: lo marcamos como dato no válido. El de nueve mil novecientos noventa y nueve lo dejamos marcado para revisarlo."):
            self.play(nuevo_texto(cneg, "no válido", ROJO), nuevo_texto(cbig, "9999 ⚠", NARANJA))
        limpio = T("✔ Tabla limpia", 34, color=VERDE, weight=BOLD).next_to(tb, RIGHT, buff=0.5)
        with self.voz("Y ya está. Mismo contenido, pero ahora nos podemos fiar de la tabla."):
            self.play(FadeOut(e_o), FadeOut(e_o2), *[c[0].animate.set_stroke(VERDE, width=2) for f_ in tb[1:] for c in f_], Write(limpio))
        self.limpiar()

        fp = self.ficha("Pandas y DataFrame", "Pandas es la librería de Python para trabajar con tablas. Una tabla en Pandas se llama DataFrame (df).", "🐼", NARANJA)
        with self.voz("En la práctica uno todo esto se hace con Pandas, la librería de Python para tablas. Y una tabla de Pandas se llama DataFrame. Por eso en el código verás siempre d f."):
            self.play(FadeIn(fp, shift=UP))
        self.limpiar()
        lin = ['df = pd.read_csv("ventas.csv")',
               'df.isna().sum()',
               'df = df.drop_duplicates()',
               'df["ciudad"] = df["ciudad"].str.strip().str.title()',
               'df["fecha"] = pd.to_datetime(df["fecha"])',
               'df["precio"] = pd.to_numeric(df["precio"])']
        c = codigo(lin, 24).shift(UP * 0.6)
        self.play(FadeIn(c))
        expl = ["read csv: lee el fichero y lo convierte en una tabla.",
                "isna, sum: cuenta cuántos nulos hay en cada columna. Es lo primero que se mira.",
                "drop duplicates: tira las filas repetidas.",
                "strip quita los espacios de los lados, y title pone la primera letra en mayúscula.",
                "to datetime convierte el texto en fecha de verdad.",
                "Y to numeric convierte el texto en número."]
        m = None
        for i, texto in enumerate(expl):
            nm = marca(c[1][i])
            with self.voz(texto):
                self.play(Create(nm) if m is None else Transform(m, nm))
                if m is None:
                    m = nm
        self.limpiar()

        # ---------------- 5. CALIDAD ----------------
        s = self.seccion(5, "Calidad de datos y documentar")
        dims = [("🧩", "Completitud", "¿Falta algo?", AZUL), ("🎯", "Exactitud", "¿Es verdad?", VERDE),
                ("🔗", "Consistencia", "¿Se escribe igual siempre?", MORADO), ("☝️", "Unicidad", "¿Hay repetidos?", NARANJA),
                ("📏", "Validez", "¿Cumple las reglas?", ROJO), ("🕒", "Actualidad", "¿Está al día?", AMARILLO)]
        tarjetas = VGroup()
        for e, n_, q_, col in dims:
            r = RoundedRectangle(corner_radius=0.2, width=4.0, height=1.45, stroke_color=col, fill_color="#1e293b", fill_opacity=1)
            txt = VGroup(T(n_, 28, color=col, weight=BOLD), T(q_, 21)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            g = VGroup(E(e, 50), txt).arrange(RIGHT, buff=0.25)
            if g.width > 3.7:
                g.scale_to_fit_width(3.7)
            tarjetas.add(VGroup(r, g.move_to(r)))
        tarjetas.arrange_in_grid(2, 3, buff=(0.3, 0.35)).shift(DOWN * 0.1)
        with self.voz("¿Cómo sabemos si unos datos son de calidad? Se miran seis cosas, que se llaman dimensiones de calidad."):
            pass
        with self.voz("Completitud: ¿falta algo?, como la ciudad vacía. Exactitud: ¿es verdad?, como la edad de doscientos cincuenta años."):
            self.play(FadeIn(tarjetas[0], scale=0.8))
            self.play(FadeIn(tarjetas[1], scale=0.8))
        with self.voz("Consistencia: ¿se escribe igual en todas partes?, como Barcelona y B C N. Unicidad: ¿hay repetidos?"):
            self.play(FadeIn(tarjetas[2], scale=0.8))
            self.play(FadeIn(tarjetas[3], scale=0.8))
        with self.voz("Validez: ¿cumple las reglas?, por ejemplo, un precio no puede ser negativo. Y actualidad: ¿está al día, o son datos de hace dos años?"):
            self.play(FadeIn(tarjetas[4], scale=0.8))
            self.play(FadeIn(tarjetas[5], scale=0.8))
        self.limpiar()

        tit = T("Antes y después de limpiar", 32, color=AMARILLO).to_edge(UP, buff=0.9)
        met = [("Completitud", 0.88, 1.0), ("Unicidad", 0.93, 1.0), ("Fechas válidas", 0.71, 1.0)]
        grupo = VGroup()
        for nombre, a, d in met:
            et = T(nombre, 26)
            ba = Rectangle(width=6 * a, height=0.35, fill_color=ROJO, fill_opacity=0.85, stroke_width=0)
            bd = Rectangle(width=6 * d, height=0.35, fill_color=VERDE, fill_opacity=0.85, stroke_width=0)
            ta, td = T(f"{int(a * 100)} %", 22, color=ROJO), T(f"{int(d * 100)} %", 22, color=VERDE)
            fila = VGroup(et, VGroup(VGroup(ba, ta).arrange(RIGHT, buff=0.15), VGroup(bd, td).arrange(RIGHT, buff=0.15)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)).arrange(RIGHT, buff=0.4)
            grupo.add(fila)
        grupo.arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(DOWN * 0.3)
        for f_ in grupo:
            f_[1].align_to(grupo[0][1], LEFT)
        ley = VGroup(T("■ original", 22, color=ROJO), T("■ limpio", 22, color=VERDE)).arrange(RIGHT, buff=0.5).next_to(tit, DOWN, buff=0.2)
        with self.voz("En la práctica se pide medir esto con números, antes y después de limpiar. Por ejemplo: antes, el ochenta y ocho por ciento de las casillas estaba lleno; después, el cien."):
            self.play(Write(tit), FadeIn(ley))
            self.play(LaggedStart(*[FadeIn(f_[0]) for f_ in grupo], *[GrowFromEdge(f_[1][0][0], LEFT) for f_ in grupo], lag_ratio=0.2), run_time=2)
            self.play(*[FadeIn(f_[1][0][1]) for f_ in grupo])
        with self.voz("Así demuestras que tu limpieza ha servido para algo."):
            self.play(LaggedStart(*[GrowFromEdge(f_[1][1][0], LEFT) for f_ in grupo], lag_ratio=0.2), *[FadeIn(f_[1][1][1]) for f_ in grupo], run_time=2)
        self.limpiar()

        diario = tabla([["Qué hice", "Por qué", "Filas"],
                        ["Quitar duplicados", "misma venta dos veces", "312"],
                        ["Ciudad vacía → «Desconocida»", "no se puede saber", "45"],
                        ["Precio negativo → no válido", "es imposible", "3"]], [4.6, 3.8, 1.2], h=0.62, size=24).shift(UP * 0.5)
        with self.voz("Y algo que el profe valora mucho: documentar cada decisión. Qué has hecho, por qué lo has hecho, y a cuántas filas ha afectado."):
            self.play(FadeIn(diario[0]))
            self.play(LaggedStart(*[FadeIn(f_, shift=RIGHT * 0.2) for f_ in diario[1:]], lag_ratio=0.5), run_time=3)
        fd = self.ficha("Documentar", "Apuntar cada decisión de limpieza: qué, por qué y cuántas filas. Como una receta que otro pueda repetir.", "📒", VERDE).scale(0.7).to_edge(DOWN, buff=1.35)
        with self.voz("Es como escribir una receta: otra persona tiene que poder repetir exactamente lo mismo y llegar al mismo resultado."):
            self.play(FadeIn(fd, shift=UP))
        self.limpiar()
        orig = VGroup(E("📄", 80), T("original", 26, color=GRIS)).arrange(DOWN).shift(LEFT * 3.5)
        cand = E("🔒", 45).move_to(orig[0].get_corner(UR))
        copia = VGroup(E("📄", 80), T("copia limpia", 26, color=VERDE)).arrange(DOWN).shift(RIGHT * 3.5)
        fl = Arrow(orig.get_right(), copia.get_left(), buff=0.4, color=VERDE)
        tc = T("código Python", 24, color=VERDE).next_to(fl, UP, buff=0.1)
        with self.voz("Y la regla de oro: el archivo original no se toca nunca. Se deja guardado bajo llave, y la versión limpia se crea con código, a partir de él."):
            self.play(FadeIn(orig), FadeIn(cand, scale=1.5))
            self.play(GrowArrow(fl), Write(tc), FadeIn(copia, shift=RIGHT))
        self.limpiar()

        # ---------------- 6. PIPELINE ----------------
        s = self.seccion(6, "El pipeline: ETL y ELT")
        fpi = self.ficha("Pipeline", "Una cadena de pasos automáticos por la que pasan los datos, como una cadena de montaje en una fábrica.", "🏭", AZUL)
        with self.voz("Todo esto no se hace a mano cada vez. Se monta un pipeline, que significa tubería. Es una cadena de pasos automáticos, como una cadena de montaje en una fábrica."):
            self.play(FadeIn(fpi, shift=UP))
        self.limpiar(0.4)
        fuentes = VGroup(caja("CSV\nventas", AZUL, 2.0, 1.0, 24, "📄"), caja("API\ncatálogo", MORADO, 2.0, 1.0, 24, "🌐"),
                         caja("HTML\ncompetencia", NARANJA, 2.0, 1.0, 24, "🕸️")).arrange(DOWN, buff=0.35).move_to(LEFT * 5.3 + UP * 0.3)
        pE = caja("E\nExtraer", AZUL, 1.7, 1.2, 28).move_to(LEFT * 2.4 + UP * 0.3)
        pT = caja("T\nTransformar", AMARILLO, 1.9, 1.2, 28).move_to(RIGHT * 0.4 + UP * 0.3)
        pL = caja("L\nCargar", VERDE, 1.7, 1.2, 28).move_to(RIGHT * 3.1 + UP * 0.3)
        dest = VGroup(E("🏛️", 80), T("destino", 22, color=VERDE)).arrange(DOWN, buff=0.1).move_to(RIGHT * 5.5 + UP * 0.3)
        fl_ = VGroup(*[Arrow(f_.get_right(), pE.get_left(), buff=0.1, stroke_width=3, color=GRIS) for f_ in fuentes],
                     Arrow(pE.get_right(), pT.get_left(), buff=0.1, color=GRIS), Arrow(pT.get_right(), pL.get_left(), buff=0.1, color=GRIS),
                     Arrow(pL.get_right(), dest.get_left(), buff=0.1, color=GRIS))
        with self.voz("El pipeline más clásico se llama E T L, por tres palabras en inglés: Extract, Transform y Load. Extraer, transformar y cargar."):
            self.play(LaggedStart(FadeIn(fuentes), FadeIn(pE), FadeIn(pT), FadeIn(pL), FadeIn(dest), lag_ratio=0.3), Create(fl_), run_time=3)
        piezas = VGroup()
        formas = [Triangle, Circle, Square]
        colores = [AZUL, MORADO, NARANJA]
        anims = []
        for k in range(9):
            i = k % 3
            p = formas[i](color=colores[i], fill_color=colores[i], fill_opacity=0.9).scale(0.17).rotate(0.4 * k).move_to(fuentes[i])
            piezas.add(p)
            enE = p.copy().move_to(pE)
            limpia = Square(0.3, color=VERDE, fill_color=VERDE, fill_opacity=0.9).move_to(pT)
            enL = limpia.copy().move_to(pL)
            fin_ = limpia.copy().move_to(dest[0]).set_opacity(0)
            anims.append(Succession(Transform(p, enE), Transform(p, limpia), Transform(p, enL), Transform(p, fin_), run_time=3.2))
        with self.voz("Mira la cadena. De cada fuente salen datos con formas distintas. En la T se limpian y se dejan todos iguales. Y en la L se guardan en su destino."):
            self.add(piezas)
            self.play(LaggedStart(*anims, lag_ratio=0.25), run_time=7)
        self.remove(piezas)
        with self.voz("Extract, extraer: leer los datos de cada fuente. En la práctica dos hay tres: un CSV con setenta y cinco mil ventas, una API con el catálogo, y una web con los precios de la competencia."):
            self.play(Indicate(pE, color=AZUL), Indicate(fuentes, color=AZUL), run_time=2)
        with self.voz("Transform, transformar: todo lo que hemos visto. Limpiar, normalizar nombres y tipos, y unir las tablas entre sí."):
            self.play(Indicate(pT, color=AMARILLO), run_time=1.5)
        with self.voz("Load, cargar: guardar el resultado final en su sitio. Una base de datos, un data warehouse, o un fichero Parquet. Ahora veremos qué son."):
            self.play(Indicate(pL, color=VERDE), Indicate(dest), run_time=1.5)
        self.limpiar()
        f1 = self.ficha("API", "Una ventanilla por la que un programa le pide datos a otro. Pides «dame los productos» y te contesta en JSON.", "🛎️", MORADO).shift(UP * 1.6)
        f2 = self.ficha("Web scraping", "Leer una página web con un programa y sacar sus datos. Como copiar a mano, pero automático.", "🕸️", NARANJA).shift(DOWN * 1.4)
        with self.voz("Una API es como el camarero de un restaurante: tú no entras en la cocina, le pides el plato y te lo trae. Ojo: muchas APIs te dan los datos por páginas, y hay que ir pidiendo página tras página hasta el final."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y web scraping es leer una página web con un programa y sacar los datos que te interesan, como los precios."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # join
        ventas = tabla([["venta", "producto"], ["V1", "7"], ["V2", "3"], ["V3", "7"]], [1.3, 1.6], h=0.55, size=24).move_to(LEFT * 4.3 + UP * 0.6)
        catal = tabla([["producto", "nombre"], ["3", "Gorra"], ["7", "Zapatilla"]], [1.6, 1.9], h=0.55, size=24).move_to(LEFT * 0.2 + UP * 0.9)
        tv_ = T("Ventas", 26, color=AZUL).next_to(ventas, UP, buff=0.2)
        tc_ = T("Catálogo", 26, color=MORADO).next_to(catal, UP, buff=0.2)
        with self.voz("Una parte clave de transformar es unir tablas. Aquí tenemos las ventas, y el catálogo con el nombre de cada producto. La columna que tienen en común es producto."):
            self.play(FadeIn(ventas), FadeIn(catal), Write(tv_), Write(tc_))
        lazos = VGroup(*[Line(ventas[i][1].get_right(), catal[j][0].get_left(), color=AMARILLO, stroke_width=3) for i, j in [(1, 2), (2, 1), (3, 2)]])
        res = tabla([["venta", "producto", "nombre"], ["V1", "7", "Zapatilla"], ["V2", "3", "Gorra"], ["V3", "7", "Zapatilla"]], [1.1, 1.4, 1.7], h=0.5, size=22).move_to(RIGHT * 4.4 + UP * 0.3)
        with self.voz("Unir, que en inglés se dice join o merge, es buscar para cada venta su producto en el catálogo y pegarle el nombre. Tres ventas entran, tres ventas salen."):
            self.play(Create(lazos), run_time=1.5)
            self.play(FadeIn(res, shift=LEFT))
        self.limpiar()
        f1 = self.ficha("Clave (key)", "La columna que identifica cada fila, como el DNI de una persona. Sirve para unir tablas.", "🔑", AMARILLO).shift(UP * 1.6)
        f2 = self.ficha("Join / merge", "Unir dos tablas por su clave: a cada venta se le pegan los datos de su producto.", "🔗", AZUL).shift(DOWN * 1.4)
        with self.voz("La columna que sirve para unir se llama clave. Es como el DNI: identifica cada fila sin confusión."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y la unión se llama join, o merge en Pandas."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        ventas = tabla([["venta", "producto"], ["V1", "7"], ["V2", "3"], ["V3", "7"]], [1.3, 1.6], h=0.55, size=24).move_to(LEFT * 4.3 + UP * 0.6)
        catal = tabla([["producto", "nombre"], ["3", "Gorra"], ["7", "Zapatilla"], ["7", "Zapatilla X"]], [1.6, 2.1], h=0.55, size=24).move_to(LEFT * 0.1 + UP * 0.9)
        with self.voz("Pero cuidado con esta trampa. ¿Y si en el catálogo el producto siete aparece dos veces?"):
            self.play(FadeIn(ventas), FadeIn(catal))
            self.play(catal[2][0][0].animate.set_fill(ROJO, opacity=0.4), catal[3][0][0].animate.set_fill(ROJO, opacity=0.4))
        res = tabla([["venta", "nombre"], ["V1", "Zapatilla"], ["V1", "Zapatilla X"], ["V2", "Gorra"], ["V3", "Zapatilla"], ["V3", "Zapatilla X"]], [1.1, 2.1], h=0.48, size=22).move_to(RIGHT * 4.6 + UP * 0.3)
        cuenta = T("3 ventas → 5 filas  ✘", 30, color=ROJO, weight=BOLD).next_to(res, DOWN, buff=0.3).shift(LEFT * 1.5)
        with self.voz("Entonces cada venta del producto siete se copia dos veces. Entran tres ventas, y salen cinco filas. Te acabas de inventar dos ventas."):
            self.play(FadeIn(res, shift=LEFT))
            self.play(Write(cuenta))
        with self.voz("Por eso la práctica insiste: antes de unir, comprueba que la clave no esté repetida, y cuenta las filas antes y después."):
            self.play(Indicate(cuenta, color=ROJO))
        self.limpiar()

        # ELT
        pE = caja("E\nExtraer", AZUL, 1.8, 1.1, 26).move_to(LEFT * 4.0 + UP * 1.9)
        pT = caja("T\nTransformar", AMARILLO, 2.0, 1.1, 26).move_to(LEFT * 1.1 + UP * 1.9)
        pL = caja("L\nCargar", VERDE, 1.8, 1.1, 26).move_to(RIGHT * 1.8 + UP * 1.9)
        d1 = E("🏛️", 70).move_to(RIGHT * 4.6 + UP * 1.9)
        etl = VGroup(pE, pT, pL, d1)
        etl_f = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.1, color=GRIS) for a, b in zip(etl[:-1], etl[1:])])
        tetl = T("ETL", 34, color=AMARILLO, weight=BOLD).next_to(pE, LEFT, buff=0.3)
        with self.voz("Hay una variante que se llama E L T. Las mismas letras, en otro orden."):
            self.play(FadeIn(etl), Create(etl_f), Write(tetl))
        qE, qL, qT = pE.copy(), pL.copy(), pT.copy()
        qE.move_to(LEFT * 4.0 + DOWN * 0.4)
        qL.move_to(LEFT * 1.1 + DOWN * 0.4)
        lago = VGroup(E("🏞️", 60), T("en bruto", 20, color=GRIS)).arrange(DOWN, buff=0.05).next_to(qL, DOWN, buff=0.1)
        qT.move_to(RIGHT * 1.8 + DOWN * 0.4)
        d2 = d1.copy().move_to(RIGHT * 4.6 + DOWN * 0.4)
        elt_f = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.1, color=GRIS) for a, b in zip([qE, qL, qT], [qL, qT, d2])])
        telt = T("ELT", 34, color=MORADO, weight=BOLD).next_to(qE, LEFT, buff=0.3)
        with self.voz("En E L T primero se carga todo en bruto, tal cual llega, en un gran almacén barato. Y se transforma después, cuando hace falta."):
            self.play(TransformFromCopy(pE, qE), TransformFromCopy(pL, qL), TransformFromCopy(pT, qT), FadeIn(d2), Write(telt), run_time=2)
            self.play(Create(elt_f), FadeIn(lago, shift=UP * 0.2))
        with self.voz("Es como hacer la compra. En E T L lavas y cortas la verdura antes de guardarla en la nevera. En E L T metes toda la compra en la despensa, y la preparas cuando vas a cocinar."):
            self.play(Indicate(tetl), Indicate(pT))
            self.play(Indicate(telt), Indicate(qT))
        self.limpiar()

        # idempotencia
        boton = E("🔘", 90).shift(LEFT * 4.5 + UP * 0.3)
        tb_ = T("Ejecutar pipeline", 24, color=GRIS).next_to(boton, DOWN)
        mal = T("Pipeline malo:  3 filas", 32, color=WHITE).shift(RIGHT * 1.5 + UP * 1.0)
        bien = T("Pipeline bueno: 3 filas", 32, color=WHITE).shift(RIGHT * 1.5 + DOWN * 0.6)
        with self.voz("Otra palabra que sale mucho: idempotente. Fíjate. Tenemos dos pipelines, y cada uno ha guardado tres filas."):
            self.play(FadeIn(boton), FadeIn(tb_), Write(mal), Write(bien))
        with self.voz("Si por error los ejecutas otra vez, el malo vuelve a añadir las mismas filas: seis. Y otra vez: nueve. El bueno se queda en tres, pase lo que pase."):
            for k in [6, 9]:
                self.play(boton.animate.scale(0.85), run_time=0.2)
                self.play(boton.animate.scale(1 / 0.85), Transform(mal, T(f"Pipeline malo:  {k} filas  ✘", 32, color=ROJO).move_to(mal).align_to(mal, LEFT)),
                          Transform(bien, T("Pipeline bueno: 3 filas  ✔", 32, color=VERDE).move_to(bien).align_to(bien, LEFT)), run_time=0.8)
                self.wait(0.6)
        fi = self.ficha("Idempotente", "Que ejecutarlo dos veces da lo mismo que una. Como el botón del ascensor: pulsarlo cinco veces no lo llama cinco veces.", "🛗", VERDE).scale(0.7).to_edge(DOWN, buff=1.35)
        with self.voz("Idempotente significa eso: ejecutarlo dos veces da el mismo resultado que una. Como el botón del ascensor: aunque lo pulses cinco veces, el ascensor viene una."):
            self.play(FadeIn(fi, shift=UP))
        self.limpiar()

        # logs
        log = codigo(["10:00:01  INFO   Leídas 75.000 ventas del CSV",
                      "10:00:04  INFO   API: 194 productos en 7 páginas",
                      "10:00:09  AVISO  Eliminadas 312 ventas duplicadas",
                      "10:00:12  ERROR  Producto 999 no está en el catálogo",
                      "10:00:15  INFO   Guardado ventas_final.parquet"], 24,
                     t2c={"INFO": VERDE, "AVISO": AMARILLO, "ERROR": ROJO}).shift(UP * 0.6)
        with self.voz("Y un buen pipeline va apuntando todo lo que hace en un log. Hora, tipo de mensaje y qué ha pasado."):
            self.play(FadeIn(log[0]))
            self.play(LaggedStart(*[FadeIn(f_, shift=UP * 0.1) for f_ in log[1]], lag_ratio=0.5), run_time=3.5)
        fl = self.ficha("Log", "El diario del pipeline: apunta qué hace, cuándo, y qué falla. Como la caja negra de un avión.", "📒", AMARILLO).scale(0.7).to_edge(DOWN, buff=1.35)
        with self.voz("Un log es como la caja negra de un avión: si algo sale mal, lo lees y sabes exactamente en qué paso falló. Aquí, por ejemplo, un producto que no existe en el catálogo."):
            self.play(Indicate(log[1][3], color=ROJO))
            self.play(FadeIn(fl, shift=UP))
        self.limpiar()
        bp = self.lista([("🧱", "Cada paso en su propia función"), ("🔁", "Idempotente: repetirlo no estropea nada"),
                         ("📒", "Logs: apuntar lo que pasa"), ("✅", "Validar entre paso y paso"), ("🗺️", "Un diagrama del flujo")], size=30)
        with self.voz("Resumiendo, las buenas prácticas de un pipeline: cada paso en su función, idempotente, con logs, comprobando que todo va bien entre paso y paso, y con un diagrama que lo explique."):
            self.play(LaggedStart(*[FadeIn(f_, shift=RIGHT * 0.3) for f_ in bp], lag_ratio=0.4), run_time=4)
        self.limpiar()

        # ---------------- 7. ALMACENAMIENTO ----------------
        s = self.seccion(7, "Dónde se guardan los datos")
        wh = VGroup(E("🏛️", 90), T("Data warehouse", 28, color=AZUL, weight=BOLD)).arrange(DOWN, buff=0.15).move_to(LEFT * 4.4 + UP * 1.3)
        lk = VGroup(E("🏞️", 90), T("Data lake", 28, color=VERDE, weight=BOLD)).arrange(DOWN, buff=0.15).move_to(UP * 1.3)
        lh = VGroup(E("🏡", 90), T("Lakehouse", 28, color=MORADO, weight=BOLD)).arrange(DOWN, buff=0.15).move_to(RIGHT * 4.4 + UP * 1.3)
        estantes = VGroup(*[Square(0.32, color=AZUL, fill_color=AZUL, fill_opacity=0.8) for _ in range(12)]).arrange_in_grid(3, 4, buff=0.08).next_to(wh, DOWN, buff=0.35)
        with self.voz("¿Y dónde acaban los datos? Primera opción: un data warehouse, un almacén de datos. Es como una biblioteca: todo limpio, ordenado en tablas, listo para hacer informes."):
            self.play(FadeIn(wh))
            self.play(LaggedStart(*[FadeIn(q, shift=DOWN * 0.3) for q in estantes], lag_ratio=0.08), run_time=2)
        revuelto = VGroup(*[f_(color=c, fill_color=c, fill_opacity=0.8).scale(0.15).rotate(np.random.uniform(0, 3)) for f_, c in
                            zip([Triangle, Circle, Square, Star, Triangle, Circle, Square, Circle, Triangle, Star], [ROJO, AZUL, NARANJA, AMARILLO, VERDE, MORADO, AZUL, NARANJA, ROJO, VERDE])])
        for q in revuelto:
            q.move_to(lk.get_bottom() + DOWN * np.random.uniform(0.5, 1.6) + RIGHT * np.random.uniform(-1.2, 1.2))
        with self.voz("Segunda: un data lake, un lago de datos. Ahí se tira todo en bruto, de cualquier tipo: tablas, JSON, fotos, logs. Es barato y cabe todo, pero si no lo cuidas se convierte en un pantano."):
            self.play(FadeIn(lk))
            self.play(LaggedStart(*[FadeIn(q, shift=DOWN * 0.8) for q in revuelto], lag_ratio=0.1), run_time=2)
        mezcla = VGroup(estantes[:4].copy(), revuelto[:4].copy()).arrange(RIGHT, buff=0.3).next_to(lh, DOWN, buff=0.4)
        with self.voz("Y tercera: el lakehouse, la mezcla. Guarda todo como un lago, barato, pero con el orden de un almacén. Es lo que más se usa hoy."):
            self.play(FadeIn(lh))
            self.play(FadeIn(mezcla, shift=DOWN * 0.3))
        self.limpiar()

        filas = [["id", "ciudad", "fecha", "precio"]] + [[str(i), c, "02-0" + str(i), p] for i, c, p in [(1, "BCN", "20"), (2, "MAD", "35"), (3, "VLC", "12")]]
        colc = [AZUL, VERDE, NARANJA, MORADO]
        cel = VGroup()
        for i in range(4):
            for j in range(4):
                cel.add(VGroup(Rectangle(width=0.95, height=0.5, stroke_color=FONDO, stroke_width=2, fill_color=colc[j], fill_opacity=0.85 if i else 0.5),
                               T(filas[i][j], 18, color=BLACK if i else WHITE)))
        for c_ in cel:
            c_[1].move_to(c_[0])
        cel.arrange_in_grid(4, 4, buff=0).move_to(UP * 1.9)
        with self.voz("Y ahora, en qué formato se guardan. Compara CSV con Parquet. Aquí tienes una tabla, cada columna con su color."):
            self.play(FadeIn(cel))
        csv = cel.copy()
        par = cel.copy()
        csv_orden = [csv[i * 4 + j] for i in range(4) for j in range(4)]
        par_orden = [par[i * 4 + j] for j in range(4) for i in range(4)]
        VGroup(*csv_orden).arrange(RIGHT, buff=0).scale(0.75).move_to(UP * 0.1)
        VGroup(*par_orden).arrange(RIGHT, buff=0).scale(0.75).move_to(DOWN * 1.6)
        tcsv = T("CSV: fila a fila", 26, color=AMARILLO).next_to(VGroup(*csv_orden), UP, buff=0.15).align_to(VGroup(*csv_orden), LEFT)
        tpar = T("Parquet: columna a columna", 26, color=AMARILLO).next_to(VGroup(*par_orden), UP, buff=0.15).align_to(VGroup(*par_orden), LEFT)
        with self.voz("El CSV guarda los datos fila a fila: primero toda la fila uno, luego toda la fila dos... Los colores quedan mezclados."):
            self.play(TransformFromCopy(cel, csv), Write(tcsv), run_time=2)
        with self.voz("Parquet los guarda columna a columna: todos los id juntos, todas las ciudades juntas, todos los precios juntos."):
            self.play(TransformFromCopy(cel, par), Write(tpar), run_time=2)
        q_ = T("Pregunta: ¿cuánto suman los precios?", 26, color=WHITE).to_edge(UP, buff=0.3).shift(RIGHT * 2)
        lupa1 = SurroundingRectangle(csv_orden[0], color=ROJO, buff=0.03)
        with self.voz("Ahora queremos sumar los precios. Con CSV hay que leerlo todo, casilla por casilla, aunque solo nos interese una columna."):
            self.play(FadeIn(q_))
            self.play(Create(lupa1))
            self.play(lupa1.animate.become(SurroundingRectangle(VGroup(*csv_orden), color=ROJO, buff=0.03)), run_time=2.5, rate_func=linear)
        lupa2 = SurroundingRectangle(VGroup(*par_orden[12:]), color=VERDE, buff=0.03)
        with self.voz("Con Parquet, vamos directos al bloque de los precios y leemos solo eso. Con millones de filas, la diferencia es enorme."):
            self.play(Create(lupa2))
        with self.voz("Además, como los datos iguales están juntos, se comprimen muy bien. Un Parquet suele ocupar varias veces menos que el mismo CSV."):
            self.play(VGroup(*par_orden, lupa2).animate.scale(0.55, about_edge=LEFT), run_time=1.5)
        self.limpiar()
        f1 = self.ficha("Parquet", "Formato que guarda los datos por columnas y comprimidos. Ocupa menos y se lee mucho más rápido para analizar.", "🗜️", MORADO)
        with self.voz("Resumen: CSV es simple y lo abre cualquiera, pero es lento y pesado. Parquet es columnar y comprimido: ideal para analizar muchos datos."):
            self.play(FadeIn(f1, shift=UP))
        self.limpiar()

        # ---------------- 8. SHOPDATA ----------------
        s = self.seccion(8, "El caso «Crisis en ShopData»")
        tienda = VGroup(E("🏬", 100), T("ShopData", 30, color=AMARILLO, weight=BOLD)).arrange(DOWN).shift(LEFT * 4.3 + UP * 0.4)
        sens = VGroup(*[VGroup(E(e, 50), T(t, 20, color=GRIS)).arrange(DOWN, buff=0.08) for e, t in
                        [("🌡️", "temperatura"), ("💧", "humedad"), ("⚡", "energía"), ("🚪", "puertas"), ("⚙️", "máquinas")]]).arrange(RIGHT, buff=0.45).shift(RIGHT * 1.6 + UP * 0.4)
        with self.voz("Vamos al caso de la práctica tres: Crisis en ShopData. ShopData tiene almacenes llenos de sensores: temperatura, humedad, consumo de energía, puertas, máquinas."):
            self.play(FadeIn(tienda))
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in sens], lag_ratio=0.2), run_time=2)
        fe = self.ficha("Evento", "Cada mensaje que manda un sensor. Por ejemplo: «10:00:00, cámara 3, 9 grados».", "📨", AZUL).scale(0.7).to_edge(DOWN, buff=1.35)
        with self.voz("Cada mensaje que manda un sensor se llama evento. Por ejemplo: a las diez en punto, la cámara tres marca nueve grados."):
            self.play(FadeIn(fe, shift=UP))
        self.limpiar()
        ax = Axes(x_range=[0, 60, 10], y_range=[0, 14, 2], x_length=9, y_length=4, tips=False, axis_config={"color": GRIS}).shift(DOWN * 0.3)
        xl = T("minutos →", 20, color=GRIS).next_to(ax, DOWN, buff=0.1)
        yl = T("°C", 22, color=GRIS).next_to(ax, LEFT, buff=0.1)
        lim = DashedLine(ax.c2p(0, 8), ax.c2p(60, 8), color=ROJO)
        tl = T("máximo seguro: 8 °C", 20, color=ROJO).next_to(lim, UP, buff=0.05).align_to(lim, LEFT)
        temp = ax.plot(lambda x: 4 + 7 / (1 + np.exp(-(x - 15) / 3)) - 6 / (1 + np.exp(-(x - 48) / 3)), x_range=[0, 60], color=AZUL, stroke_width=5)
        with self.voz("Un día, una cámara frigorífica se calentó. Pasó del límite seguro de temperatura y se quedó ahí demasiado tiempo."):
            self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(lim), FadeIn(tl))
            self.play(Create(temp), run_time=3)
        al = VGroup(E("🚨", 50), T("aviso", 20, color=ROJO)).arrange(DOWN, buff=0.05).move_to(ax.c2p(42, 12.6))
        zona = Rectangle(width=ax.c2p(42, 0)[0] - ax.c2p(17, 0)[0], height=ax.c2p(0, 11)[1] - ax.c2p(0, 8)[1], fill_color=ROJO, fill_opacity=0.2, stroke_width=0)
        zona.move_to((ax.c2p(17, 8) + ax.c2p(42, 11)) / 2)
        with self.voz("La alerta sí llegó al sistema, pero cuando el responsable recibió el aviso, ya era tarde. Hubo que tirar mercancía."):
            self.play(FadeIn(zona))
            self.play(FadeIn(al, scale=1.5))
        self.limpiar()
        pasos_l = [("Ingesta", 4, AZUL), ("Procesar", 3, MORADO), ("Avisar", 9, NARANJA)]
        x0 = -5.5
        esc = 0.62
        segs = VGroup()
        for nombre, sg, col in pasos_l:
            r = Rectangle(width=sg * esc, height=0.7, fill_color=col, fill_opacity=0.85, stroke_width=0)
            r.move_to(RIGHT * (x0 + sg * esc / 2) + UP * 0.6)
            etq = T(f"{nombre}\n{sg} s", 20).move_to(r)
            segs.add(VGroup(r, etq))
            x0 += sg * esc
        limite = DashedLine(RIGHT * (-5.5 + 10 * esc) + UP * 1.6, RIGHT * (-5.5 + 10 * esc) + DOWN * 0.4, color=VERDE)
        tlim = T("límite: 10 s", 22, color=VERDE).next_to(limite, UP, buff=0.1)
        total = T("Total: 4 + 3 + 9 = 16 s  ✘", 32, color=ROJO, weight=BOLD).move_to(DOWN * 1.2)
        with self.voz("El requisito de ShopData es que el aviso llegue al responsable en menos de diez segundos. Ese tiempo de espera se llama latencia."):
            self.play(Create(limite), Write(tlim))
        with self.voz("El viaje tiene tres tramos: que el evento llegue al sistema, que se procese, y que se envíe el aviso. En este ejemplo, cuatro, más tres, más nueve: dieciséis segundos. Suspenso."):
            self.play(LaggedStart(*[GrowFromEdge(sg_, LEFT) for sg_ in segs], lag_ratio=0.8), run_time=3)
            self.play(Write(total))
        fl_ = self.ficha("Latencia", "El tiempo de espera desde que pasa algo hasta que alguien se entera. Como el retraso de un WhatsApp.", "⏱️", NARANJA).scale(0.7).to_edge(DOWN, buff=1.35)
        with self.voz("Latencia es el retraso, como cuando un mensaje de WhatsApp tarda en llegar. Y separarla por tramos te dice dónde está el atasco."):
            self.play(FadeIn(fl_, shift=UP))
        self.limpiar()
        eje = NumberLine(x_range=[0, 40, 10], length=10, color=GRIS, include_numbers=False).shift(DOWN * 0.2)
        nums = VGroup(*[T(f"{v} s", 20, color=GRIS).next_to(eje.n2p(v), DOWN, buff=0.15) for v in [0, 10, 20, 30, 40]])
        vals = [2, 3, 3.5, 4, 4.5, 5, 5, 5.5, 6, 6, 6.5, 7, 7, 7.5, 8, 8.5, 9, 22, 31, 38]
        pts = VGroup(*[Dot(eje.n2p(v) + UP * 0.35, radius=0.1, color=VERDE if v < 10 else ROJO) for v in vals])
        apilar = {}
        for p, v in zip(pts, vals):
            k = round(v)
            apilar[k] = apilar.get(k, 0) + 1
            p.shift(UP * 0.25 * (apilar[k] - 1))
        lin10 = DashedLine(eje.n2p(10) + DOWN * 0.1, eje.n2p(10) + UP * 2, color=VERDE)
        with self.voz("Otra lección de la práctica: no basta con mirar la media. Aquí hay veinte avisos. La mayoría llegan en menos de diez segundos."):
            self.play(Create(eje), FadeIn(nums), Create(lin10))
            self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.3) for p in pts[:17]], lag_ratio=0.1), run_time=2)
        with self.voz("Pero unos pocos tardan veinte, treinta, casi cuarenta segundos. Esos peores casos son justo los que te hunden. Por eso se miran los percentiles noventa y cinco y noventa y nueve, que miden la cola de los más lentos."):
            self.play(LaggedStart(*[FadeIn(p, scale=2) for p in pts[17:]], lag_ratio=0.4), run_time=2)
            self.play(Circumscribe(pts[17:], color=ROJO))
        self.limpiar()
        sos = self.lista([("🌡️", "Sensores que dan valores imposibles (−80 °C)"),
                          ("👯", "Eventos duplicados"),
                          ("🐌", "Eventos que llegan con mucho retraso"),
                          ("🔀", "Unidades distintas: °F y °C, W y kW"),
                          ("🏷️", "Sensores con el almacén mal configurado")], size=28)
        with self.voz("Además, el equipo técnico sospecha de varias cosas: sensores que dan valores imposibles, eventos repetidos, eventos que llegan tarde..."):
            self.play(LaggedStart(*[FadeIn(f_, shift=RIGHT * 0.3) for f_ in sos[:3]], lag_ratio=0.4), run_time=2.5)
        with self.voz("...unidades mezcladas, unos en grados Fahrenheit y otros en Celsius, y sensores que dicen estar en un almacén cuando el registro oficial dice otro."):
            self.play(LaggedStart(*[FadeIn(f_, shift=RIGHT * 0.3) for f_ in sos[3:]], lag_ratio=0.4), run_time=2)
        self.limpiar()
        cf_ = VGroup(T("77 °F  →  ¿°C?", 44, color=NARANJA), T("(77 − 32) × 5 ÷ 9", 40), T("= 45 × 5 ÷ 9 = 25 °C", 44, color=VERDE)).arrange(DOWN, buff=0.4)
        with self.voz("Por ejemplo, un sensor marca setenta y siete. ¿Es mucho? En Fahrenheit, setenta y siete son veinticinco grados Celsius. Se resta treinta y dos, se multiplica por cinco y se divide entre nueve."):
            self.play(Write(cf_[0]))
            self.play(Write(cf_[1]))
            self.play(Write(cf_[2]))
        with self.voz("Si mezclas unidades sin convertir, las alertas saltan cuando no toca, o no saltan cuando sí."):
            pass
        self.limpiar()
        crec = VGroup(T("500", 60, color=AZUL, weight=BOLD), T("→", 60, color=GRIS), T("30.000", 60, color=ROJO, weight=BOLD)).arrange(RIGHT, buff=0.5).shift(UP * 2)
        td = T("dispositivos", 26, color=GRIS).next_to(crec, DOWN, buff=0.15)
        with self.voz("Y la parte de escala: ShopData tiene ahora quinientos dispositivos, y quiere pasar a treinta mil. Sesenta veces más. Echemos cuentas."):
            self.play(Write(crec), FadeIn(td))
        calc = VGroup(T("30.000 sensores × 1 evento cada 10 s  =  3.000 eventos por segundo", 26),
                      T("3.000 × 240 bytes  =  720 KB cada segundo", 26),
                      T("720 KB × 86.400 segundos del día  ≈  62 GB al día", 26),
                      T("62 GB × 30 días  ≈  1,9 TB al mes", 28, color=AMARILLO)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.5)
        if calc.width > 12.5:
            calc.scale_to_fit_width(12.5)
        with self.voz("Treinta mil sensores, cada uno manda un evento cada diez segundos: tres mil eventos por segundo. Cada evento ocupa doscientos cuarenta bytes."):
            self.play(Write(calc[0]), run_time=2)
            self.play(Write(calc[1]), run_time=1.5)
        with self.voz("Por los ochenta y seis mil cuatrocientos segundos del día, unos sesenta y dos gigas diarios. Y en un mes, casi dos teras. Y eso sin contar los picos."):
            self.play(Write(calc[2]), run_time=1.5)
            self.play(Write(calc[3]), run_time=1.5)
        self.limpiar()
        mision = self.lista([("🔍", "Investigar los eventos con Python"), ("🩺", "Diagnosticar los problemas con evidencias"),
                             ("📈", "Calcular si aguanta el crecimiento"), ("🏗️", "Diseñar una arquitectura Big Data"),
                             ("💶", "Sin pasar de 7.000 € al mes")], size=30)
        with self.voz("Así que tu misión en la práctica es: investigar los datos con Python, encontrar los problemas con pruebas, calcular si el sistema aguanta, y diseñar una arquitectura nueva sin pasar de siete mil euros al mes."):
            self.play(LaggedStart(*[FadeIn(f_, shift=RIGHT * 0.3) for f_ in mision], lag_ratio=0.4), run_time=4)
        self.limpiar()
        frase = VGroup(T("«Una arquitectura más potente", 38, color=AMARILLO), T("no es necesariamente una arquitectura mejor.»", 38, color=AMARILLO)).arrange(DOWN, buff=0.2)
        with self.voz("Y quédate con la frase del enunciado: una arquitectura más potente no es necesariamente mejor. La buena es la que cumple los requisitos, con el dinero que hay."):
            self.play(Write(frase), run_time=2.5)
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "Big Data = 5 V: volumen, velocidad, variedad, veracidad, valor",
            "O(n) crece igual que los datos; O(n²) se dispara",
            "Si no cabe en un ordenador → repartir en un cluster",
            "Estructurados (tablas) · semiestructurados (JSON) · no estructurados",
            "Datos sucios: nulos, duplicados, formatos, tipos, outliers",
            "Calidad: completitud, exactitud, consistencia, unicidad, validez, actualidad",
            "Documentar cada decisión y no tocar nunca el original",
            "ETL: extraer → transformar → cargar. ELT: cargar en bruto y luego transformar",
            "Pipeline bueno: idempotente, con logs y validaciones. Ojo con los joins",
            "Warehouse ordenado · lake en bruto · lakehouse mezcla · Parquet > CSV",
        ])
        if filas.width > 12.8:
            filas.scale_to_fit_width(12.8).next_to(tit, DOWN, buff=0.5)
        with self.voz("Resumen. Big Data son las cinco uves. Lo que es O de n al cuadrado se dispara con muchos datos, y si no caben en un ordenador, se reparten en un cluster."):
            self.play(LaggedStart(*[FadeIn(f_, shift=RIGHT * 0.2) for f_ in filas[:4]], lag_ratio=0.4))
        with self.voz("Los datos sucios se limpian uno a uno: nulos, duplicados, formatos, tipos y outliers. Se mide la calidad y se documenta cada decisión."):
            self.play(LaggedStart(*[FadeIn(f_, shift=RIGHT * 0.2) for f_ in filas[4:7]], lag_ratio=0.4))
        with self.voz("Todo eso se automatiza con un pipeline E T L, idempotente y con logs. Y el resultado se guarda, mejor en Parquet, en un warehouse, un lake o un lakehouse."):
            self.play(LaggedStart(*[FadeIn(f_, shift=RIGHT * 0.2) for f_ in filas[7:]], lag_ratio=0.4))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("💪", 120), T("¡Ya sabes lo básico de los datos en Big Data!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Con esto ya puedes entender las tres prácticas de este bloque. En el siguiente vídeo, Spark y Power BI. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
