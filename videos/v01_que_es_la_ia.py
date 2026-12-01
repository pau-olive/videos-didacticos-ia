from base import *


def caja(texto, color=AZUL, size=26, ancho=None, alto=None):
    """Cajita con texto dentro (para diagramas)."""
    t = T(texto, size, color=WHITE)
    w = ancho or t.width + 0.5
    h = alto or t.height + 0.4
    r = RoundedRectangle(corner_radius=0.15, width=w, height=h, stroke_color=color,
                         fill_color="#1e293b", fill_opacity=1, stroke_width=3)
    return VGroup(r, t.move_to(r))


def flecha(a, b, color=GRIS, **kw):
    return Arrow(a.get_right(), b.get_left(), buff=0.12, stroke_width=4, color=color,
                 max_tip_length_to_length_ratio=0.25, **kw)


def ajusta(m, ancho=12.8):
    if m.width > ancho:
        m.scale_to_fit_width(ancho)
    return m


class Video(Clase):
    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("MP2 · Sistemes d'aprenentatge automàtic  ·  Vídeo de repaso", "¿Qué es la Inteligencia Artificial?", "🤖")
        self.decir("Hola Pau. Este es el primer vídeo, el que pone los cimientos de todo el curso. Vamos a ver qué es de verdad la inteligencia artificial, de dónde viene y hasta dónde llega.")
        self.decir("Como siempre, cada palabra rara que salga la explicamos con un ejemplo de la vida normal. No hace falta saber nada antes.")
        self.limpiar()

        mapa = self.lista([
            ("🧩", "1. ¿Qué es la IA? ¿Y un algoritmo?"),
            ("📧", "2. Programa normal vs. machine learning"),
            ("⏳", "3. La historia de la IA"),
            ("🎚️", "4. IA débil, IA fuerte y superinteligencia"),
            ("🧭", "5. Embeddings: palabras convertidas en números"),
            ("⚖️", "6. La IA débil: usos, ventajas y problemas"),
            ("🦾", "7. La IA fuerte y por qué ChatGPT no lo es"),
            ("🇪🇺", "8. La ley europea: AI Act y RGPD"),
        ], size=27, buff=0.24)
        mapa.move_to(UP * 0.5)
        with self.voz("Este es el plan. Ocho pasos, de lo más sencillo a lo más complicado. Vamos uno por uno."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.15), run_time=3.5)
        self.limpiar()

        # ---------------- 1. QUÉ ES LA IA ----------------
        s = self.seccion(1, "¿Qué es la IA? ¿Y un algoritmo?")
        persona = E("🧑", 110).shift(LEFT * 4.5 + UP * 0.6)
        tareas = VGroup(
            VGroup(E("👀", 50), T("reconocer una cara", 26)).arrange(RIGHT, buff=0.25),
            VGroup(E("🗣️", 50), T("entender lo que le dicen", 26)).arrange(RIGHT, buff=0.25),
            VGroup(E("🌍", 50), T("traducir un idioma", 26)).arrange(RIGHT, buff=0.25),
            VGroup(E("🤔", 50), T("decidir o predecir algo", 26)).arrange(RIGHT, buff=0.25),
            VGroup(E("🎨", 50), T("escribir un texto o dibujar", 26)).arrange(RIGHT, buff=0.25),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(RIGHT * 1.3 + UP * 0.5)
        with self.voz("Empecemos por lo básico. Piensa en cosas que, si las hace una persona, decimos que hace falta ser listo: reconocer una cara, entender lo que te dicen, traducir, decidir algo, o escribir un texto."):
            self.play(FadeIn(persona))
            self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in tareas], lag_ratio=0.35), run_time=3.5)
        robot = E("🤖", 110).move_to(persona)
        with self.voz("Pues la inteligencia artificial es eso mismo: conseguir que un ordenador haga esas tareas que, hechas por una persona, diríamos que necesitan inteligencia."):
            self.play(Transform(persona, robot), run_time=1.5)
            self.play(LaggedStart(*[Indicate(t[1], color=AMARILLO) for t in tareas], lag_ratio=0.3), run_time=2.5)
        self.limpiar()
        f1 = self.ficha("Inteligencia Artificial (IA)", "Sistemas que hacen tareas que, si las hiciera una persona, diríamos que necesitan inteligencia: reconocer, decidir, predecir, hablar...", "🤖", AZUL)
        with self.voz("Esta es la definición que tienes que saber. Y un detalle que dijo tu profe: en el fondo, la IA son modelos matemáticos de probabilidad muy avanzados. No hay magia ni un cerebro dentro: son cuentas, muchísimas cuentas."):
            self.play(FadeIn(f1, shift=UP))
        self.limpiar()

        self.decir("Ahora, otra palabra que vas a oír todo el rato: algoritmo. Te lo explico con una receta de cocina.")
        pasos = VGroup(*[VGroup(E(e, 60), T(t, 22)).arrange(DOWN, buff=0.2) for e, t in [
            ("🥔", "1. Pelar\npatatas"), ("🔪", "2. Cortar"), ("🍳", "3. Freír\ncon huevo"), ("🍽️", "4. Servir")]])
        pasos.arrange(RIGHT, buff=1.2).shift(UP * 0.8)
        fls = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.15, color=GRIS, stroke_width=4) for a, b in zip(pasos[:-1], pasos[1:])])
        tit = T("Receta de la tortilla = un algoritmo", 30, color=AMARILLO).next_to(pasos, DOWN, buff=0.7)
        with self.voz("Una receta es una lista de pasos, en orden, que si los sigues llegas siempre al resultado. Pelar las patatas, cortarlas, freírlas con el huevo, y servir. Eso es un algoritmo."):
            for i, p in enumerate(pasos):
                self.play(FadeIn(p, shift=UP * 0.3), run_time=0.6)
                if i < len(fls):
                    self.play(GrowArrow(fls[i]), run_time=0.4)
            self.play(Write(tit))
        self.limpiar()
        f2 = self.ficha("Algoritmo", "Una lista ordenada de pasos para llegar a un resultado. Como una receta de cocina o las instrucciones de montar un mueble.", "📋", VERDE)
        with self.voz("Algoritmo: una secuencia ordenada de pasos para llegar a un resultado. Como una receta, o como las instrucciones para montar un mueble. En la IA, esos pasos son operaciones matemáticas."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 2. TRADICIONAL VS ML ----------------
        s = self.seccion(2, "Programa normal vs. machine learning")
        self.decir("Ahora, la idea más importante de todo el vídeo. La diferencia entre un programa de toda la vida y uno que aprende.")
        datos = caja("Datos", AZUL)
        reglas = caja("Reglas\n(escritas a mano)", NARANJA, 24)
        prog = VGroup(E("🖥️", 70))
        resp = caja("Respuestas", VERDE)
        izq = VGroup(datos, reglas).arrange(DOWN, buff=0.4)
        fila1 = VGroup(izq, prog, resp).arrange(RIGHT, buff=1.2).shift(UP * 1.1)
        t1 = T("Programa tradicional", 28, color=GRIS).next_to(fila1, UP, buff=0.3)
        a1 = VGroup(Arrow(datos.get_right(), prog.get_left(), buff=0.15, color=GRIS), Arrow(reglas.get_right(), prog.get_left(), buff=0.15, color=GRIS),
                    flecha(prog, resp))
        with self.voz("En un programa tradicional, el programador escribe las reglas a mano. Entran los datos, el programa sigue las reglas, y salen las respuestas. Por ejemplo, una calculadora."):
            self.play(Write(t1))
            self.play(FadeIn(datos), FadeIn(reglas))
            self.play(GrowArrow(a1[0]), GrowArrow(a1[1]), FadeIn(prog))
            self.play(GrowArrow(a1[2]), FadeIn(resp))
        datos2 = caja("Datos", AZUL)
        resp2 = caja("Respuestas\n(ejemplos)", VERDE, 24)
        ent = VGroup(E("🏋️", 70))
        reg2 = caja("Reglas\n(¡las aprende!)", NARANJA, 24)
        izq2 = VGroup(datos2, resp2).arrange(DOWN, buff=0.4)
        fila2 = VGroup(izq2, ent, reg2).arrange(RIGHT, buff=1.2).shift(DOWN * 1.3)
        fila2.align_to(fila1, LEFT)
        t2 = T("Machine learning", 28, color=AMARILLO).next_to(fila2, UP, buff=0.25)
        a2 = VGroup(Arrow(datos2.get_right(), ent.get_left(), buff=0.15, color=GRIS), Arrow(resp2.get_right(), ent.get_left(), buff=0.15, color=GRIS),
                    flecha(ent, reg2))
        with self.voz("En machine learning le damos la vuelta. Le damos los datos y también las respuestas correctas, muchos ejemplos. Y el ordenador, entrenando, descubre él solo las reglas."):
            self.play(Write(t2))
            self.play(TransformFromCopy(datos, datos2), TransformFromCopy(resp, resp2), run_time=1.5)
            self.play(GrowArrow(a2[0]), GrowArrow(a2[1]), FadeIn(ent))
            self.play(GrowArrow(a2[2]), TransformFromCopy(reglas, reg2), run_time=1.5)
        self.decir("Fíjate: las respuestas y las reglas se han cambiado de sitio. Esto es lo que más preguntan en el examen.")
        self.play(Indicate(reglas, color=AMARILLO), Indicate(reg2, color=AMARILLO))
        self.limpiar()

        f = self.ficha("Machine learning", "Aprendizaje automático: el ordenador aprende las reglas él solo a partir de muchos ejemplos, en vez de que se las escribamos.", "🎓", AMARILLO)
        with self.voz("Machine learning significa aprendizaje automático. Es la forma de hacer IA que más se usa hoy: aprender las reglas a partir de ejemplos."):
            self.play(FadeIn(f, shift=UP))
        self.limpiar()

        # spam
        self.decir("Vamos a verlo con un ejemplo real: el filtro de spam de tu correo. Spam son esos correos basura que nadie ha pedido.")
        correo = VGroup(E("📧", 80), T("«¡Gana dinero GRATIS!»", 28)).arrange(RIGHT, buff=0.3).shift(LEFT * 3 + UP * 1.6)
        regla = caja("SI contiene «GRATIS»\n→ es spam", NARANJA, 26).shift(RIGHT * 3.3 + UP * 1.6)
        papelera = E("🗑️", 70).shift(RIGHT * 3.3 + DOWN * 0.3)
        with self.voz("Con un programa tradicional, el programador escribe una regla: si el correo dice gratis, es spam. Llega un correo que dice gana dinero gratis, y a la papelera. Perfecto."):
            self.play(FadeIn(correo), FadeIn(regla))
            self.play(FadeIn(papelera))
            self.play(correo.animate.scale(0.4).move_to(papelera.get_center()), run_time=1.2)
            self.play(FadeOut(correo), Indicate(papelera))
        truco = VGroup(E("📧", 80), T("«¡Gana dinero GR4TIS!»", 28, color=ROJO)).arrange(RIGHT, buff=0.3).shift(LEFT * 3 + UP * 1.6)
        bandeja = VGroup(E("📥", 70), T("tu bandeja", 22, color=GRIS)).arrange(DOWN, buff=0.1).shift(LEFT * 3 + DOWN * 0.4)
        susto = E("😱", 60).next_to(bandeja, RIGHT, buff=0.3)
        with self.voz("Pero el que manda spam no es tonto. Escribe gratis con un cuatro en vez de la a. La regla ya no lo pilla, y el correo se cuela en tu bandeja. Tendrías que escribir miles de reglas, y nunca acabarías."):
            self.play(FadeIn(truco))
            self.play(Indicate(regla, color=ROJO))
            self.play(FadeIn(bandeja), truco.animate.scale(0.4).move_to(bandeja.get_center() + UP * 0.9), run_time=1.2)
            self.play(FadeIn(susto, scale=1.5))
        self.limpiar()

        sobres = VGroup()
        for i in range(12):
            es = i % 3 != 1
            sobres.add(VGroup(E("📧", 46), T("spam" if es else "normal", 18, color=ROJO if es else VERDE)).arrange(DOWN, buff=0.06))
        sobres.arrange_in_grid(3, 4, buff=(0.4, 0.25)).shift(LEFT * 4 + UP * 0.4)
        modelo = E("🤖", 100).shift(RIGHT * 0.3 + UP * 0.4)
        with self.voz("Con machine learning hacemos otra cosa. Le damos miles de correos que ya están marcados: este es spam, este es normal. Son los ejemplos con su respuesta."):
            self.play(LaggedStart(*[FadeIn(x, scale=0.6) for x in sobres], lag_ratio=0.08), run_time=2)
            self.play(FadeIn(modelo))
        pistas = VGroup(*[T(x, 24, color=c) for x, c in [
            ("«gratis», «gr4tis», «urgente»", NARANJA), ("muchos enlaces", NARANJA), ("remitente desconocido", NARANJA), ("te llama por tu nombre", VERDE)]]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).shift(RIGHT * 4.1 + UP * 0.4)
        with self.voz("El modelo los estudia y descubre él solo las pistas: ciertas palabras, aunque estén mal escritas, muchos enlaces, un remitente raro. Nadie se las ha dicho."):
            self.play(LaggedStart(*[x.animate.scale(0.3).move_to(modelo) for x in sobres], lag_ratio=0.05), run_time=2)
            self.remove(*sobres)
            self.play(Indicate(modelo))
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.3) for p in pistas], lag_ratio=0.4), run_time=2.5)
        nuevo = VGroup(E("📧", 60), T("correo nuevo", 22)).arrange(DOWN, buff=0.1).shift(LEFT * 4 + DOWN * 1.7)
        res = T("97 % spam → papelera", 30, color=ROJO, weight=BOLD).shift(RIGHT * 2.5 + DOWN * 1.7)
        with self.voz("Y cuando llega un correo nuevo que nunca ha visto, el modelo calcula: noventa y siete por ciento de que sea spam. A la papelera. Y si el truco cambia, se vuelve a entrenar con correos nuevos."):
            self.play(FadeIn(nuevo))
            self.play(Create(Arrow(nuevo.get_right(), res.get_left(), buff=0.2, color=GRIS)), Write(res))
        self.limpiar()

        f3 = self.ficha("Modelo", "El programa que ha aprendido. Le das un ejemplo nuevo y te da una respuesta (una predicción).", "🤖", MORADO).shift(UP * 1.6)
        f4 = self.ficha("Entrenar", "Enseñar al modelo con muchos ejemplos, como hacer muchos ejercicios antes de un examen.", "🏋️", NARANJA).shift(DOWN * 1.3)
        with self.voz("Dos palabras de este ejemplo. Modelo: el programa que ha aprendido. Le das algo nuevo y te da una respuesta, que se llama predicción."):
            self.play(FadeIn(f3, shift=UP))
        with self.voz("Y entrenar: el proceso de enseñarle con ejemplos, como cuando haces muchos ejercicios antes de un examen."):
            self.play(FadeIn(f4, shift=UP))
        self.limpiar()

        # muñecas rusas
        c1 = Ellipse(width=12, height=5.6, color=AZUL, fill_opacity=0.12).shift(DOWN * 0.1)
        c2 = Ellipse(width=8.6, height=4.2, color=AMARILLO, fill_opacity=0.12).shift(DOWN * 0.45 + RIGHT * 0.9)
        c3 = Ellipse(width=5.4, height=2.8, color=MORADO, fill_opacity=0.15).shift(DOWN * 0.8 + RIGHT * 1.7)
        c4 = Ellipse(width=2.6, height=1.3, color=VERDE, fill_opacity=0.2).shift(DOWN * 1.1 + RIGHT * 2.4)
        l1 = T("Inteligencia Artificial", 28, color=AZUL).move_to(UP * 2.35)
        l2 = T("Machine learning", 26, color=AMARILLO).move_to(UP * 1.35 + RIGHT * 0.2)
        l3 = T("Deep learning", 24, color=MORADO).move_to(UP * 0.25 + RIGHT * 1.2)
        l4 = T("IA generativa", 20, color=VERDE).move_to(c4)
        with self.voz("Para ordenarlo todo, piensa en unas muñecas rusas, una dentro de otra. La más grande es la inteligencia artificial. Dentro está el machine learning, lo que aprende de ejemplos."):
            self.play(Create(c1), Write(l1))
            self.play(Create(c2), Write(l2))
        with self.voz("Dentro, el deep learning, que usa redes neuronales con muchas capas. Y dentro de este, la IA generativa, la que crea textos e imágenes nuevos, como ChatGPT."):
            self.play(Create(c3), Write(l3))
            self.play(Create(c4), Write(l4))
        rob = VGroup(E("🦾", 50), T("robótica,\nestadística...", 20, color=GRIS)).arrange(DOWN, buff=0.1).shift(LEFT * 4.3 + DOWN * 0.6)
        with self.voz("Y en la IA grande también caben otras cosas que no aprenden de ejemplos, como la robótica o los modelos estadísticos clásicos."):
            self.play(FadeIn(rob))
        self.limpiar()

        # ---------------- 3. HISTORIA ----------------
        s = self.seccion(3, "La historia de la IA")
        self.decir("La IA no ha aparecido de golpe por arte de magia. Usa matemáticas de hace siglos, como la probabilidad de Bayes, del siglo dieciocho. Lo que pasa es que ahora tenemos ordenadores potentes y muchísimos datos.")
        eventos = [
            ("1950", "🧪", "Alan Turing y su test", "¿Puede una máquina hablar tan bien\nque no sepas si es una persona?", AZUL),
            ("1956", "🏫", "Dartmouth", "En un congreso en EE. UU. se inventa\nel nombre «Inteligencia Artificial».", AZUL),
            ("1970s", "❄️", "Primer invierno", "Prometieron demasiado y no llegó.\nSe acaba el dinero y el interés.", GRIS),
            ("1980s", "📚", "Sistemas expertos", "Miles de reglas SI... ENTONCES...\nescritas a mano por expertos.", NARANJA),
            ("1990", "❄️", "Segundo invierno", "Los sistemas expertos eran caros\ny se rompían con casos nuevos.", GRIS),
            ("1997", "♟️", "Deep Blue", "El ordenador de IBM gana al ajedrez\nal campeón del mundo, Kasparov.", NARANJA),
            ("2012", "🖼️", "AlexNet", "Una red neuronal profunda con GPUs\narrasa reconociendo imágenes.", MORADO),
            ("2016", "⚫", "AlphaGo", "Gana al campeón del mundo de Go,\nun juego muchísimo más difícil.", MORADO),
            ("2017", "🔤", "Transformer", "Google inventa la pieza con la que\nse fabrican ChatGPT y compañía.", VERDE),
            ("2022", "💬", "ChatGPT", "Cualquiera puede hablar con una IA.\nLa IA llega a todo el mundo.", VERDE),
        ]
        xs = np.linspace(-6.0, 6.0, len(eventos))
        y0 = 1.3
        linea = Line(LEFT * 6.4 + UP * y0, RIGHT * 6.4 + UP * y0, color=GRIS, stroke_width=4)
        self.play(Create(linea), run_time=1)
        puntos, iconos, anios = VGroup(), VGroup(), VGroup()
        for x, (a, e, n, d, c) in zip(xs, eventos):
            puntos.add(Dot([x, y0, 0], radius=0.1, color=c))
            iconos.add(E(e, 46).move_to([x, y0 + 0.65, 0]))
            anios.add(T(a, 18, color=c).move_to([x, y0 - 0.35, 0]))
        frases = [
            "En 1950, Alan Turing, un matemático inglés, se pregunta si una máquina puede pensar. Propone una prueba: si hablas con ella por escrito y no sabes si es una persona o una máquina, la máquina ha ganado.",
            "En 1956, en un congreso en la universidad de Dartmouth, en Estados Unidos, se inventa el nombre: inteligencia artificial. Desde entonces existe la palabra.",
            "Pero prometieron demasiado: que en pocos años las máquinas pensarían como nosotros. No pasó, y en los años setenta se acabó el dinero. A eso se le llama un invierno de la IA.",
            "En los años ochenta vuelven con los sistemas expertos: programas con miles de reglas del tipo si pasa esto, entonces haz aquello, escritas a mano por médicos o ingenieros.",
            "Pero eran carísimos de mantener y fallaban con cualquier caso que no estuviera en sus reglas. Así que llega el segundo invierno de la IA.",
            "En 1997, Deep Blue, de IBM, gana al ajedrez al campeón del mundo, Gari Kaspárov. Ojo: no aprendía. Calculaba millones de jugadas por segundo, a lo bruto, con reglas.",
            "En 2012 llega el gran cambio: AlexNet, una red neuronal profunda entrenada con tarjetas gráficas, arrasa en un concurso de reconocer imágenes. Empieza la era del deep learning.",
            "En 2016, AlphaGo gana al campeón del mundo de Go, un juego de mesa chino con más jugadas posibles que átomos en el universo. Y esta vez, había aprendido jugando.",
            "En 2017, unos investigadores de Google publican el Transformer. Es la pieza con la que se fabrican todos los chatbots modernos. La te de GPT viene de ahí.",
            "Y en 2022 sale ChatGPT, y de repente cualquier persona puede hablar con una IA desde el móvil. Por eso ahora todo el mundo habla de inteligencia artificial.",
        ]
        panel = None
        for i, ((a, e, n, d, c), fr) in enumerate(zip(eventos, frases)):
            nuevo = VGroup(
                E(e, 90),
                VGroup(T(f"{a} · {n}", 34, color=c, weight=BOLD), T(d, 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.25),
            ).arrange(RIGHT, buff=0.5).move_to(DOWN * 1.1)
            marco = RoundedRectangle(corner_radius=0.25, width=11.5, height=nuevo.height + 0.5, stroke_color=c,
                                     fill_color="#1e293b", fill_opacity=1).move_to(nuevo)
            nuevo = VGroup(marco, nuevo)
            with self.voz(fr):
                anims = [GrowFromCenter(puntos[i]), FadeIn(iconos[i], shift=DOWN * 0.3), FadeIn(anios[i])]
                if panel is None:
                    self.play(*anims, FadeIn(nuevo, shift=UP * 0.3))
                    panel = nuevo
                else:
                    self.play(*anims, FadeOut(panel, shift=LEFT * 0.5), FadeIn(nuevo, shift=LEFT * 0.5))
                    panel = nuevo
                if c == GRIS:
                    self.play(Wiggle(iconos[i]))
        self.play(FadeOut(panel))
        # curva del interés
        ax = Axes(x_range=[0, 9, 1], y_range=[0, 10, 5], x_length=12, y_length=3.2, tips=False,
                  axis_config={"color": GRIS, "include_ticks": False}).move_to([0, -1.0, 0])
        ys = [2, 3.5, 1.2, 4, 1.5, 3, 5.5, 6.5, 7.5, 9.8]
        curva = ax.plot(lambda x: np.interp(x, range(10), ys), x_range=[0, 9, 0.05], color=AMARILLO, stroke_width=5)
        et = T("interés y dinero en la IA", 22, color=AMARILLO).next_to(ax, UP, buff=0.05).to_edge(LEFT, buff=0.6).shift(DOWN * 0.3)
        with self.voz("Si dibujamos el interés por la IA a lo largo del tiempo, se ve clarísimo: subidas, dos inviernos, y desde 2012 un cohete que no para."):
            self.play(Create(ax), FadeIn(et))
            self.play(Create(curva), run_time=3)
        self.limpiar()
        f1 = self.ficha("Sistema experto", "Un programa con miles de reglas SI... ENTONCES... escritas a mano por expertos. Es IA de la antigua: no aprende.", "📚", NARANJA).shift(UP * 1.6)
        f2 = self.ficha("GPU (tarjeta gráfica)", "Un chip que hace miles de cuentas a la vez. Se inventó para videojuegos y es perfecto para entrenar redes.", "🎮", MORADO).shift(DOWN * 1.3)
        with self.voz("Dos palabras de esta historia. Sistema experto: un programa lleno de reglas escritas a mano. Es inteligencia artificial, pero de la antigua: no aprende nada."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y GPU, la tarjeta gráfica. Se inventó para los videojuegos, pero hace miles de cuentas a la vez, y eso es justo lo que necesita una red neuronal para entrenar. Sin GPUs no habría IA moderna."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 4. TIPOS ----------------
        s = self.seccion(4, "IA débil, IA fuerte y superinteligencia")
        self.decir("Ahora, la clasificación más importante del tema uno. Hay tres tipos de IA según lo lista que es. Lo vamos a ver con un gráfico de barras.")
        tareas = ["ajedrez", "conducir", "cocinar", "charlar", "pintar"]

        def grafico(valores, color, titulo, x):
            base = Line([-1.9, -1.6, 0], [1.9, -1.6, 0], color=GRIS)
            bars = VGroup()
            for k, v in enumerate(valores):
                b = Rectangle(width=0.5, height=max(v, 0.02) * 2.6, fill_color=color, fill_opacity=0.9, stroke_width=0)
                b.move_to([-1.5 + k * 0.75, -1.6, 0], aligned_edge=DOWN)
                bars.add(b)
            humano = DashedLine([-2.0, -1.6 + 1.3, 0], [2.0, -1.6 + 1.3, 0], color=WHITE, stroke_width=2)
            nombres = VGroup(*[T(t, 14, color=GRIS).rotate(PI / 4).move_to([-1.5 + k * 0.75, -2.05, 0]) for k, t in enumerate(tareas)])
            tt = T(titulo, 28, color=color, weight=BOLD).move_to([0, 2.0, 0])
            return VGroup(base, bars, humano, nombres, tt).shift(RIGHT * x)

        g1 = grafico([1.0, 0, 0, 0, 0], AZUL, "IA débil", -4.4)
        g2 = grafico([0.5, 0.5, 0.5, 0.5, 0.5], VERDE, "IA fuerte", 0)
        g3 = grafico([0.95, 0.95, 0.95, 0.95, 0.95], MORADO, "Superinteligencia", 4.4)
        nh = T("- - nivel humano", 18, color=WHITE).move_to([4.4, -0.0, 0]).next_to(g1[2], RIGHT, buff=0.05).shift(LEFT * 1.2 + UP * 0.25)
        with self.voz("La IA débil, también llamada estrecha, hace una sola cosa, y la hace muy bien, incluso mejor que tú. Este programa es un crack al ajedrez, pero no sabe conducir, ni cocinar, ni charlar. Fuera de su tarea, cero."):
            self.play(Create(g1[0]), Create(g1[2]), FadeIn(g1[3]), Write(g1[4]))
            self.play(GrowFromEdge(g1[1][0], DOWN), *[FadeIn(b) for b in g1[1][1:]])
        with self.voz("La línea blanca discontinua es el nivel de una persona normal."):
            self.play(Indicate(g1[2], color=AMARILLO, scale_factor=1.05))
        with self.voz("La IA fuerte, o general, sería como una persona: sabe hacer de todo a nivel humano, entiende el mundo, y si aprende una cosa, la aprovecha para aprender otras."):
            self.play(Create(g2[0]), Create(g2[2]), FadeIn(g2[3]), Write(g2[4]))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in g2[1]], lag_ratio=0.2))
        with self.voz("Y la superinteligencia estaría por encima de la persona más lista en todo. Esto ya es pura especulación y ciencia ficción."):
            self.play(Create(g3[0]), Create(g3[2]), FadeIn(g3[3]), Write(g3[4]))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in g3[1]], lag_ratio=0.2))
        self.limpiar()
        f1 = self.ficha("IA débil (estrecha)", "Hace UNA tarea concreta muy bien. Es TODA la IA que existe hoy: Siri, Alexa, Netflix, el traductor... y ChatGPT.", "🎯", AZUL).shift(UP * 1.6)
        f2 = self.ficha("IA fuerte (general, AGI)", "Inteligencia como la humana en cualquier tarea: razona, entiende, aprende de todo y tiene consciencia. Hoy NO existe.", "🦾", VERDE).shift(DOWN * 1.3)
        with self.voz("Apúntate esto en grande. Toda la inteligencia artificial que existe hoy es IA débil. Siri, Alexa, las recomendaciones de Netflix, el traductor de Google. Y sí, también ChatGPT."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("La IA fuerte, que en inglés llaman AGI, de inteligencia artificial general, hoy no existe. Es una meta, o un miedo, según a quién preguntes."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # verdadero / falso
        self.decir("Vamos a hacer la actividad uno de clase, verdadero o falso. Piensa tú la respuesta antes de que salga.")
        frases_vf = [
            ("La IA débil hace tareas concretas y limitadas.", True),
            ("La IA fuerte podría razonar y tener consciencia.", True),
            ("Siri o Alexa son IA fuerte.", False),
            ("La IA débil se adapta sola a cualquier situación nueva.", False),
            ("La IA fuerte ya se usa en aplicaciones comerciales.", False),
        ]
        filas = VGroup(*[T(f, 26) for f, _ in frases_vf]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).shift(LEFT * 0.9 + UP * 0.5)
        self.play(LaggedStart(*[FadeIn(f) for f in filas], lag_ratio=0.2), run_time=2)
        explic = [
            "Uno: la IA débil hace tareas concretas. Verdadero.",
            "Dos: la IA fuerte podría razonar y tener consciencia, como nosotros. Verdadero, al menos en teoría.",
            "Tres: Siri y Alexa son IA fuerte. Falso. Son IA débil: si les preguntas algo fuera de lo suyo, se pierden.",
            "Cuatro: la IA débil se adapta sola a cualquier situación. Falso. Si cambia el problema, hay que volver a entrenarla.",
            "Cinco: la IA fuerte ya se usa en empresas. Falso. No existe todavía.",
        ]
        for (f, v), fila, ex in zip(frases_vf, filas, explic):
            marca = T("V" if v else "F", 30, color=VERDE if v else ROJO, weight=BOLD).next_to(filas, RIGHT, buff=0.6).match_y(fila)
            with self.voz(ex):
                self.play(FadeIn(marca, scale=1.6), fila.animate.set_color(VERDE if v else ROJO))
        self.limpiar()

        # ---------------- 5. EMBEDDINGS ----------------
        s = self.seccion(5, "Embeddings: palabras convertidas en números")
        self.decir("En la clase tres, el profe enseñó una demostración de embeddings. Suena muy técnico, pero la idea es preciosa. Vamos despacito.")
        self.decir("El problema es este: un ordenador solo entiende números. No sabe qué significa la palabra gato. Así que hay que convertir cada palabra en una lista de números.")
        cab = ["ser vivo", "felino", "humano", "realeza"]
        palabras = [("gato", [0.6, 0.9, 0.1, -0.7], ROJO), ("gatito", [0.5, 0.8, -0.1, -0.6], VERDE), ("casa", [-0.8, -0.4, -0.5, -0.9], GRIS)]
        tabla = VGroup()
        heads = VGroup(*[T(c, 20, color=AMARILLO) for c in cab])
        for k, h in enumerate(heads):
            h.move_to([-1.4 + k * 1.6, 2.2, 0])
        tabla.add(heads)
        filas_t = VGroup()
        for i, (p, vals, c) in enumerate(palabras):
            y = 1.3 - i * 0.85
            nom = T(p, 28, color=c, weight=BOLD).move_to([-4.2, y, 0])
            celdas = VGroup()
            for k, v in enumerate(vals):
                r = Rectangle(width=1.4, height=0.6, stroke_color=GRIS, stroke_width=1.5).move_to([-1.4 + k * 1.6, y, 0])
                celdas.add(VGroup(r, T(f"{v:+.1f}".replace("+", " "), 24).move_to(r)))
            filas_t.add(VGroup(nom, celdas))
        with self.voz("Imagina que puntuamos cada palabra en varias preguntas, de menos uno a uno. ¿Es un ser vivo? ¿Es un felino? ¿Es humano? ¿Es de la realeza?"):
            self.play(LaggedStart(*[FadeIn(h, shift=DOWN * 0.2) for h in heads], lag_ratio=0.3))
        with self.voz("Gato: ser vivo, sí, cero coma seis. Felino, muchísimo, cero coma nueve. Gatito tiene números casi iguales. Y casa tiene números muy distintos."):
            for fl in filas_t:
                self.play(FadeIn(fl[0]), LaggedStart(*[FadeIn(c, scale=1.3) for c in fl[1]], lag_ratio=0.15), run_time=1.2)
        f = self.ficha("Embedding", "Convertir una palabra (o una imagen) en una lista de números, de forma que las cosas parecidas tengan números parecidos.", "🧭", MORADO).scale(0.72).to_edge(DOWN, buff=1.0)
        with self.voz("Esa lista de números es el embedding de la palabra. La gracia es que las palabras que significan cosas parecidas tienen números parecidos."):
            self.play(FadeIn(f, shift=UP))
        self.limpiar()

        plano = NumberPlane(x_range=[-5, 5, 1], y_range=[-3, 3, 1], x_length=8.5, y_length=4.9,
                            background_line_style={"stroke_color": "#334155", "stroke_width": 1, "stroke_opacity": 0.7},
                            axis_config={"stroke_color": GRIS}).shift(LEFT * 1.8 + UP * 0.5)
        with self.voz("Ahora el truco. Si dejamos solo dos números por palabra, podemos dibujar cada palabra como un punto en un mapa. Como unas coordenadas."):
            self.play(Create(plano), run_time=1.5)

        def pto(x, y, nombre, color, lado=DOWN):
            d = Dot(plano.c2p(x, y), radius=0.11, color=color)
            t = T(nombre, 24, color=color, weight=BOLD).next_to(d, lado, buff=0.12)
            return VGroup(d, t)
        gato, gatito, casa = pto(-3.2, 1.8, "gato", ROJO, UP), pto(-2.6, 1.3, "gatito", VERDE, RIGHT), pto(3.5, 2.4, "casa", GRIS)
        with self.voz("Gato y gatito caen muy cerca. Casa, lejísimos. En este mapa, cerca significa parecido."):
            self.play(FadeIn(gato, scale=0.5), FadeIn(gatito, scale=0.5))
            self.play(FadeIn(casa, scale=0.5))
        self.play(FadeOut(gato), FadeOut(gatito), FadeOut(casa))
        hombre, mujer = pto(-3, -2, "hombre", AZUL), pto(-3, 1, "mujer", NARANJA, UP)
        rey, reina = pto(2, -2, "rey", AMARILLO), pto(2, 1, "reina", MORADO, UP)
        with self.voz("Ahora pon cuatro palabras: hombre, mujer, rey y reina. Fíjate en cómo quedan colocadas."):
            self.play(LaggedStart(*[FadeIn(p, scale=0.5) for p in [hombre, mujer, rey, reina]], lag_ratio=0.3), run_time=2)
        v1 = Arrow(hombre[0].get_center(), mujer[0].get_center(), buff=0.12, color=NARANJA, stroke_width=5)
        v2 = Arrow(rey[0].get_center(), reina[0].get_center(), buff=0.12, color=NARANJA, stroke_width=5)
        tv = T("«hacer\nfemenino»", 20, color=NARANJA).next_to(v1, LEFT, buff=0.1)
        with self.voz("Para ir de hombre a mujer hay que dar un paso hacia arriba. Esa flecha significa algo así como hacer femenino. Y mira: para ir de rey a reina, ¡la flecha es exactamente la misma!"):
            self.play(GrowArrow(v1), FadeIn(tv))
            self.play(TransformFromCopy(v1, v2), run_time=1.5)
        cuenta = VGroup(T("rey − hombre + mujer", 30), T("≈ reina", 34, color=MORADO, weight=BOLD)).arrange(DOWN, buff=0.25).shift(RIGHT * 4.9 + UP * 0.5)
        with self.voz("Por eso se puede hacer esta suma tan famosa: rey, menos hombre, más mujer, da aproximadamente reina. ¡Estamos haciendo cuentas con significados!"):
            self.play(Write(cuenta[0]))
            self.play(Indicate(rey), Indicate(hombre), Indicate(mujer))
            self.play(Write(cuenta[1]), Flash(reina[0], color=MORADO))
        self.decir("Nadie le ha dicho al ordenador qué es la realeza o el género. Lo ha descubierto él solo leyendo millones de textos. Así es como ChatGPT entiende que dos frases dicen lo mismo con palabras distintas.")
        self.limpiar()

        # ---------------- 6. IA DÉBIL ----------------
        s = self.seccion(6, "La IA débil: usos, ventajas y problemas")
        apps = VGroup(*[VGroup(E(e, 70), T(t, 22)).arrange(DOWN, buff=0.15) for e, t in [
            ("🌍", "traductor"), ("🗣️", "asistentes\nde voz"), ("🎬", "recomendaciones"), ("🎙️", "reconocer\nla voz"),
            ("🚫", "filtro de\nspam"), ("🩺", "diagnóstico\nmédico"), ("💳", "detectar\nfraudes"), ("🚗", "ayudas al\nconducir")]])
        apps.arrange_in_grid(2, 4, buff=(1.0, 0.6)).shift(UP * 0.5)
        with self.voz("La IA débil ya está en todas partes. El traductor, Siri y Alexa, las recomendaciones de Netflix o Spotify, el dictado por voz, el filtro de spam, médicos que la usan para mirar radiografías, el banco que detecta si te han robado la tarjeta, y los coches que frenan solos."):
            self.play(LaggedStart(*[FadeIn(a, scale=0.6) for a in apps], lag_ratio=0.25), run_time=5)
        self.limpiar()

        col_v = VGroup(T("Ventajas", 32, color=VERDE, weight=BOLD),
                       *[T("✔ " + x, 24) for x in ["Muy rápida, y a gran escala", "No se cansa nunca", "Muy precisa en su tarea", "Automatiza lo repetitivo", "Personaliza (a tu gusto)"]]
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(LEFT * 3.3 + UP * 0.5)
        col_i = VGroup(T("Inconvenientes", 32, color=ROJO, weight=BOLD),
                       *[T("✘ " + x, 24) for x in ["No sale de su tarea", "Depende de los datos (sesgos)", "Privacidad de tus datos", "Caja negra: no explica por qué", "Empleos y gasto de energía"]]
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(RIGHT * 3.2 + UP * 0.5)
        sep = Line(UP * 2.8, DOWN * 2.1, color=GRIS)
        with self.voz("Ventajas: es rapidísima y puede atender a millones de personas a la vez. No se cansa ni se distrae. En su tarea es muy precisa. Hace por ti las tareas repetitivas. Y personaliza las cosas a tu gusto."):
            self.play(Create(sep), Write(col_v[0]))
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in col_v[1:]], lag_ratio=0.5), run_time=4)
        with self.voz("Inconvenientes: fuera de su tarea no sirve. Si los datos con los que aprendió eran malos o injustos, ella también lo será. Usa muchos datos personales. Muchas veces no sabe explicar por qué decide algo. Y cambia empleos y gasta mucha energía."):
            self.play(Write(col_i[0]))
            self.play(LaggedStart(*[FadeIn(x, shift=LEFT * 0.2) for x in col_i[1:]], lag_ratio=0.5), run_time=4)
        self.limpiar()
        f1 = self.ficha("Caja negra", "Cuando la IA da una respuesta pero no podemos ver ni entender POR QUÉ la ha dado.", "⬛", GRIS).shift(UP * 1.6)
        f2 = self.ficha("Sesgo", "Cuando la IA es injusta con un grupo de personas porque aprendió de datos injustos.", "⚠️", ROJO).shift(DOWN * 1.3)
        with self.voz("Dos palabras clave. Caja negra: la IA te da la respuesta, pero no puedes ver por dentro por qué. Como un amigo que siempre acierta pero nunca te explica cómo."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y sesgo: cuando la IA trata peor a un grupo de personas porque aprendió de datos que ya eran injustos. Tienes un vídeo entero sobre esto."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 7. IA FUERTE ----------------
        s = self.seccion(7, "La IA fuerte y por qué ChatGPT no lo es")
        carac = self.lista([("🪞", "Consciencia de sí misma"), ("🌱", "Aprender y adaptarse a lo nuevo"), ("🧠", "Razonamiento lógico"),
                            ("🧩", "Resolver problemas de cualquier tipo"), ("🗺️", "Planificar y prever el futuro")], size=28, buff=0.32)
        carac.shift(LEFT * 1.5 + UP * 0.4)
        with self.voz("Según tu profe, una IA fuerte tendría que cumplir cinco cosas. Consciencia de sí misma: saber que existe. Aprender y adaptarse a cosas nuevas. Razonar con lógica. Resolver problemas de cualquier tipo. Y planificar, prever el futuro."):
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in carac], lag_ratio=0.5), run_time=5)
        self.decir("Y ahora la pregunta de la actividad dos: ChatGPT habla tan bien que parece listísimo. ¿Por qué no es IA fuerte? Primero hay que entender qué hace por dentro.")
        self.limpiar()

        frase = T("El gato se subió al ...", 36).shift(UP * 2.2 + LEFT * 2)
        opciones = [("tejado", 0.55, VERDE), ("sofá", 0.30, AZUL), ("árbol", 0.12, NARANJA), ("helado", 0.03, GRIS)]
        barras = VGroup()
        for i, (p, v, c) in enumerate(opciones):
            nom = T(p, 28, color=c).move_to([-3.4, 0.9 - i * 0.75, 0], aligned_edge=RIGHT)
            b = Rectangle(width=v * 9, height=0.45, fill_color=c, fill_opacity=0.9, stroke_width=0).move_to([-3.1, 0.9 - i * 0.75, 0], aligned_edge=LEFT)
            pc = T(f"{int(v * 100)} %", 24).next_to(b, RIGHT, buff=0.15)
            barras.add(VGroup(nom, b, pc))
        with self.voz("ChatGPT es un modelo de lenguaje. Lo único que hace es adivinar cuál es la siguiente palabra más probable. Le das: el gato se subió al... y calcula probabilidades."):
            self.play(Write(frase))
            self.play(LaggedStart(*[AnimationGroup(FadeIn(b[0]), GrowFromEdge(b[1], LEFT), FadeIn(b[2])) for b in barras], lag_ratio=0.3), run_time=3)
        frase2 = T("El gato se subió al tejado", 36).move_to(frase, aligned_edge=LEFT)
        with self.voz("Tejado, cincuenta y cinco por ciento. Elige esa, la pega, y vuelve a empezar con la siguiente palabra. Así, palabra a palabra, escribe textos enteros. Muy útil, pero no piensa como tú."):
            self.play(Indicate(barras[0]), Transform(frase, frase2))
        self.limpiar()
        fl = self.ficha("LLM (modelo de lenguaje)", "Una IA entrenada con muchísimo texto que escribe adivinando la siguiente palabra más probable. ChatGPT es un LLM.", "💬", AZUL).shift(UP * 1.6)
        fg = self.ficha("GPT", "Generative Pre-trained Transformer: genera texto, viene pre-entrenado con medio internet, y usa la pieza Transformer.", "🔤", VERDE).shift(DOWN * 1.3)
        with self.voz("A esto se le llama LLM, que en inglés significa modelo grande de lenguaje. ChatGPT, Claude o Gemini son LLM."):
            self.play(FadeIn(fl, shift=UP))
        with self.voz("Y GPT significa: generativo, porque genera texto nuevo. Pre-entrenado, porque ya ha leído medio internet antes de que tú lo uses. Y Transformer, la pieza de 2017 que vimos en la historia."):
            self.play(FadeIn(fg, shift=UP))
        self.limpiar()

        tabla = VGroup()
        motivos = [
            ("🪞", "Consciencia", "No sabe que existe. No tiene deseos ni objetivos propios."),
            ("🌱", "Aprender", "No aprende mientras habla contigo: hay que reentrenarlo."),
            ("🧠", "Razonar", "Imita razonamientos que ha leído. A veces falla en lógica fácil."),
            ("🧩", "Resolver", "Solo resuelve cosas con texto; no puede actuar en el mundo."),
            ("🗺️", "Planificar", "No tiene planes propios: responde y se queda esperando."),
        ]
        for e, n, d in motivos:
            tabla.add(VGroup(E(e, 40), T(n, 24, color=AMARILLO, weight=BOLD), E("❌", 30), T(d, 21)).arrange(RIGHT, buff=0.25))
        tabla.arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(UP * 0.45)
        for fila in tabla:
            fila[2].move_to([-2.6, fila.get_y(), 0])
            fila[3].next_to(fila[2], RIGHT, buff=0.25)
        ajusta(tabla)
        frs = [
            "Consciencia: no sabe que existe. No quiere nada, no tiene objetivos propios.",
            "Aprender: no aprende de verdad mientras hablas con él. Para que sepa cosas nuevas hay que volver a entrenarlo.",
            "Razonar: imita los razonamientos que ha leído, pero a veces falla en problemas de lógica muy fáciles.",
            "Resolver problemas: solo trabaja con texto, no puede actuar en el mundo real por sí mismo.",
            "Y planificar: no tiene planes propios. Contesta, y se queda quieto esperando tu siguiente mensaje.",
        ]
        for fila, fr in zip(tabla, frs):
            with self.voz(fr):
                self.play(FadeIn(fila, shift=RIGHT * 0.3))
        self.limpiar()
        fa = self.ficha("Alucinación", "Cuando la IA se inventa algo falso, pero te lo dice con total seguridad, como si fuera verdad.", "🌀", ROJO)
        with self.voz("Y además, a veces alucina. Alucinar es cuando se inventa un dato, una cita o un libro que no existe, y te lo dice tan tranquilo. Porque no comprueba si es verdad: solo busca la palabra más probable."):
            self.play(FadeIn(fa, shift=UP))
        self.limpiar()

        col_r = VGroup(T("Riesgos", 32, color=ROJO, weight=BOLD),
                       *[T("✘ " + x, 24) for x in ["Perder el control sobre ella", "¿Quién es responsable si falla?", "Objetivos distintos a los nuestros", "Manipular información", "Quitar muchísimos empleos", "Depender demasiado de ella"]]
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(LEFT * 3.3 + UP * 0.4)
        col_p = VGroup(T("Posibilidades", 32, color=VERDE, weight=BOLD),
                       *[T("✔ " + x, 24) for x in ["Curar enfermedades", "Descubrimientos científicos", "Educación a tu medida", "Fábricas automáticas", "Asistentes de verdad listos"]]
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 3.3 + UP * 0.4)
        sep = Line(UP * 2.8, DOWN * 2.2, color=GRIS)
        with self.voz("Si algún día existiera una IA fuerte, ¿qué podría pasar? Riesgos: que perdamos el control. Que no sepamos quién es el responsable de sus decisiones. Y que sus objetivos no coincidan con los nuestros. A esto se le llama desalineación."):
            self.play(Create(sep), Write(col_r[0]))
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in col_r[1:4]], lag_ratio=0.5), run_time=3)
        with self.voz("También podría manipular información, cambiar el mundo del trabajo de golpe, y hacernos depender totalmente de ella."):
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in col_r[4:]], lag_ratio=0.5), run_time=2)
        with self.voz("Pero también tiene posibilidades enormes: curar enfermedades, acelerar la ciencia, un profesor particular para cada alumno, o fábricas que funcionen solas."):
            self.play(Write(col_p[0]))
            self.play(LaggedStart(*[FadeIn(x, shift=LEFT * 0.2) for x in col_p[1:]], lag_ratio=0.5), run_time=3.5)
        self.limpiar()
        fd = self.ficha("Desalineación", "Cuando lo que la IA intenta conseguir no coincide con lo que de verdad queremos las personas.", "🎯", NARANJA)
        with self.voz("Desalineación, con un ejemplo: le pides a una IA que acabe con el spam, y decide que lo más eficaz es borrar todos los correos. Ha cumplido la orden, pero no lo que tú querías."):
            self.play(FadeIn(fd, shift=UP))
        self.limpiar()

        self.decir("Como la IA fuerte no existe, para verla hay que ir al cine. En la actividad tres buscabais ejemplos en la ficción.")
        pelis = VGroup(*[VGroup(E(e, 80), T(n, 26, color=c, weight=BOLD), T(p, 19, color=GRIS)).arrange(DOWN, buff=0.15) for e, n, p, c in [
            ("🔴", "HAL 9000", "2001: Odisea\nen el espacio", ROJO), ("💀", "Skynet", "Terminator", NARANJA),
            ("🎧", "Samantha", "Her", MORADO), ("👩", "Ava", "Ex Machina", AZUL), ("🖖", "Data", "Star Trek", AMARILLO)]])
        pelis.arrange(RIGHT, buff=0.75).shift(UP * 0.6)
        with self.voz("HAL nueve mil, de dos mil uno, una odisea del espacio. Skynet, de Terminator, el ejemplo de clase. Samantha, de la película Her. Ava, de Ex Machina. Y Data, de Star Trek."):
            self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in pelis], lag_ratio=0.5), run_time=5)
        with self.voz("Skynet, por ejemplo, cumple todo: es consciente de sí misma, aprende sola, razona, resuelve problemas y planifica a largo plazo. Por eso da tanto miedo."):
            self.play(pelis[1].animate.scale(1.3), *[p.animate.set_opacity(0.3) for k, p in enumerate(pelis) if k != 1])
        self.limpiar()

        # ---------------- 8. AI ACT ----------------
        s = self.seccion(8, "La ley europea: AI Act y RGPD")
        self.decir("Último paso: las leyes. En Europa existe la primera gran ley del mundo sobre inteligencia artificial: el AI Act, el Reglamento europeo de IA.")
        self.decir("Su idea es muy sencilla: no trata igual a todas las IA. Las ordena por lo peligrosas que son, como una pirámide. Cuanto más arriba, más peligro y más normas.")
        niveles = [
            ("Riesgo mínimo", VERDE, "Sin obligaciones: filtros de spam, videojuegos"),
            ("Riesgo limitado", AMARILLO, "Transparencia: avisar de que es un chatbot,\nmarcar los deepfakes"),
            ("Alto riesgo", NARANJA, "Normas estrictas: sanidad, educación, empleo,\njusticia. Buenos datos y supervisión humana"),
            ("Inaceptable", ROJO, "PROHIBIDO: puntuación social, manipular,\nvigilancia biométrica masiva"),
        ]
        base_y, alto, ancho_base = -2.3, 1.25, 6.0
        cx = -3.4
        capas = VGroup()
        for i, (n, c, d) in enumerate(niveles):
            y1, y2 = base_y + i * alto, base_y + (i + 1) * alto
            w1, w2 = ancho_base * (1 - i / 4), ancho_base * (1 - (i + 1) / 4)
            pol = Polygon([cx - w1 / 2, y1, 0], [cx + w1 / 2, y1, 0], [cx + w2 / 2, y2, 0], [cx - w2 / 2, y2, 0],
                          color=c, fill_color=c, fill_opacity=0.35, stroke_width=3)
            et = T(n, 22 if i < 3 else 17, color=WHITE, weight=BOLD).move_to([cx, (y1 + y2) / 2 - (0.12 if i == 3 else 0), 0])
            desc = T(d, 19, color=c).move_to([2.9, (y1 + y2) / 2, 0])
            capas.add(VGroup(pol, et, desc))
        frs = [
            "Abajo del todo, riesgo mínimo: la mayoría de IA, como el filtro de spam o la IA de un videojuego. No tienen obligaciones especiales.",
            "Riesgo limitado: deben ser transparentes. Si hablas con un chatbot, te lo tienen que decir. Y si un vídeo es un deepfake, un vídeo falso hecho con IA, tiene que ir marcado.",
            "Alto riesgo: la IA que decide cosas importantes de tu vida, en sanidad, educación, contratar trabajadores o justicia. Se permite, pero con normas estrictas: datos de calidad, documentación, y siempre una persona supervisando.",
            "Y arriba, riesgo inaceptable: directamente prohibido. Por ejemplo, poner nota a los ciudadanos según su comportamiento, como en algunos países. Manipular a la gente sin que se dé cuenta. O vigilar a todo el mundo por la calle con reconocimiento facial, salvo excepciones muy concretas.",
        ]
        for capa, fr in zip(capas, frs):
            with self.voz(fr):
                self.play(FadeIn(capa[0], shift=UP * 0.3), Write(capa[1]))
                self.play(FadeIn(capa[2], shift=LEFT * 0.3))
        multa = T("Multas: hasta 35 millones de € o el 7 % de lo que factura la empresa", 22, color=AMARILLO).to_edge(UP, buff=0.35).shift(RIGHT * 1.2)
        with self.voz("Y quien se la salte paga caro: multas de hasta treinta y cinco millones de euros, o el siete por ciento de lo que facture la empresa en todo el mundo."):
            self.play(FadeIn(multa, shift=DOWN * 0.2))
        self.limpiar()
        fdf = self.ficha("Deepfake", "Un vídeo, foto o audio falso hecho con IA que parece real. Por ejemplo, un famoso diciendo algo que nunca dijo.", "🎭", AMARILLO).shift(UP * 1.6)
        frg = self.ficha("RGPD", "La ley europea que protege tus datos personales. También los que se usan para entrenar una IA.", "🔒", AZUL).shift(DOWN * 1.3)
        with self.voz("Deepfake: un vídeo, foto o audio falso hecho con IA que parece totalmente real."):
            self.play(FadeIn(fdf, shift=UP))
        with self.voz("Y además del AI Act está el RGPD, el Reglamento General de Protección de Datos. Protege tus datos personales: nombre, cara, ubicación. Si una empresa quiere entrenar una IA con tus datos, también tiene que cumplirlo."):
            self.play(FadeIn(frg, shift=UP))
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "IA = máquinas que hacen tareas que pedirían inteligencia a una persona",
            "Algoritmo = lista ordenada de pasos, como una receta",
            "Tradicional: datos + reglas → respuestas. ML: datos + respuestas → reglas",
            "Historia: Turing 1950, Dartmouth 1956, inviernos, Deep Blue, AlexNet 2012, ChatGPT 2022",
            "IA débil = una tarea (TODA la IA de hoy). IA fuerte = como un humano (no existe)",
            "Embedding = palabra → números. Rey − hombre + mujer ≈ reina",
            "Problemas de la IA débil: depende de los datos, sesgos, caja negra",
            "ChatGPT = LLM que adivina la siguiente palabra: no es consciente y alucina",
            "AI Act: pirámide de riesgo (mínimo, limitado, alto, prohibido) + RGPD",
        ])
        with self.voz("Resumen. La IA hace tareas que en una persona llamaríamos inteligentes. Un algoritmo es una receta de pasos. Y en machine learning las reglas no se escriben: se aprenden de ejemplos."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:3]], lag_ratio=0.4))
        with self.voz("La historia va de Turing a ChatGPT, con dos inviernos por el medio. Y toda la IA que existe hoy es débil: la fuerte todavía no existe."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[3:5]], lag_ratio=0.4))
        with self.voz("Los embeddings convierten palabras en números donde cerca significa parecido. La IA débil depende de sus datos y a veces es una caja negra."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[5:7]], lag_ratio=0.4))
        with self.voz("ChatGPT adivina la siguiente palabra, no es consciente y puede alucinar. Y en Europa, el AI Act ordena la IA en una pirámide de riesgos, junto con el RGPD."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[7:]], lag_ratio=0.4))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("💪", 120), T("¡Ya tienes los cimientos de la IA!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Con esto tienes la base para todo lo demás del curso. Si alguna parte se te ha escapado, vuelve a verla tranquilamente. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
