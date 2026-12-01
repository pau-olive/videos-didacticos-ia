from base import *


def caja(texto, color=AZUL, size=26, ancho=None, alto=None, fuente=None):
    """Cajita con texto dentro (para diagramas)."""
    t = Text(texto, font=fuente, font_size=size, color=WHITE) if fuente else T(texto, size, color=WHITE)
    w = ancho or t.width + 0.5
    h = alto or t.height + 0.4
    r = RoundedRectangle(corner_radius=0.15, width=w, height=h, stroke_color=color,
                         fill_color="#1e293b", fill_opacity=1, stroke_width=3)
    return VGroup(r, t.move_to(r))


def barras(datos, ancho_max=6.0, x0=-1.0, y0=1.0, paso=0.8, size=24):
    """Barras horizontales: datos = [(nombre, valor 0-1, color, texto_valor)]."""
    g = VGroup()
    for i, (n, v, c, tv) in enumerate(datos):
        y = y0 - i * paso
        nom = T(n, size, color=c).move_to([x0 - 0.25, y, 0], aligned_edge=RIGHT)
        b = Rectangle(width=max(v, 0.01) * ancho_max, height=0.45, fill_color=c, fill_opacity=0.9, stroke_width=0).move_to([x0, y, 0], aligned_edge=LEFT)
        pc = T(tv, size).next_to(b, RIGHT, buff=0.15)
        g.add(VGroup(nom, b, pc))
    return g


def crece(fila):
    return AnimationGroup(FadeIn(fila[0]), GrowFromEdge(fila[1], LEFT), FadeIn(fila[2]))


class Video(Clase):
    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("MP1 · Vídeo de repaso", "Sesgos y ética en la IA", "⚖️")
        self.decir("Hola Pau. En este vídeo vamos a ver por qué una inteligencia artificial puede ser injusta sin que nadie lo quiera, y qué se puede hacer para evitarlo.")
        self.decir("Al final veremos también los modelos de lenguaje y los agentes, lo que salió en el role play de Codi Vermell. Todo con palabras fáciles, como siempre.")
        self.limpiar()

        mapa = self.lista([
            ("🪞", "1. ¿Qué es un sesgo?"),
            ("🎨", "2. Tu actividad: el generador de imágenes"),
            ("🗂️", "3. Los tipos de sesgo, con casos reales"),
            ("🛠️", "4. Cómo se arregla"),
            ("💬", "5. LLM, prompts y system prompt"),
            ("🕹️", "6. IA agéntica y alucinaciones"),
        ], size=30, buff=0.32)
        with self.voz("Este es el plan. Seis pasos. Vamos uno por uno."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.15), run_time=3)
        self.limpiar()

        # ---------------- 1. QUÉ ES UN SESGO ----------------
        s = self.seccion(1, "¿Qué es un sesgo?")
        nino = E("👦", 110).shift(LEFT * 4.5 + UP * 0.4)
        cisnes = VGroup(*[E("🦢", 55) for _ in range(8)]).arrange_in_grid(2, 4, buff=0.35).shift(RIGHT * 0.5 + UP * 0.6)
        with self.voz("Imagina un niño que ha crecido en un pueblo donde todos los cisnes son blancos. Ha visto cientos de cisnes, y todos blancos."):
            self.play(FadeIn(nino))
            self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in cisnes], lag_ratio=0.15), run_time=2)
        burbuja = T("«Los cisnes son blancos.\nSiempre.»", 30, color=AMARILLO).next_to(nino, UP, buff=0.3).shift(RIGHT * 1.3)
        negro = VGroup(Circle(radius=0.45, color=GRIS, fill_color="#111111", fill_opacity=1), T("cisne\nnegro", 18, color=GRIS)).arrange(DOWN, buff=0.1).shift(RIGHT * 4.8 + UP * 0.6)
        with self.voz("Él saca una regla: los cisnes son blancos, siempre. Y cuando un día ve un cisne negro, dice: eso no es un cisne. No es mala persona: es que solo ha visto una parte del mundo."):
            self.play(Write(burbuja))
            self.play(FadeIn(negro, shift=LEFT))
            self.play(Wiggle(negro))
        self.decir("A una inteligencia artificial le pasa exactamente lo mismo. Aprende de los datos que le damos. Si los datos solo enseñan una parte del mundo, o están llenos de prejuicios, la IA los copia.")
        self.limpiar()

        f1 = self.ficha("Sesgo", "Cuando una IA trata de forma injusta, o siempre distinta, a un grupo de personas, porque aprendió de datos injustos o incompletos.", "⚖️", ROJO)
        with self.voz("Eso es un sesgo. Cuando un modelo trata de forma injusta, o sistemáticamente distinta, a un grupo de personas. Sistemáticamente quiere decir que no es un fallo suelto: le pasa una y otra vez, siempre al mismo grupo."):
            self.play(FadeIn(f1, shift=UP))
        self.limpiar()

        # espejo que amplifica
        datos = VGroup(*[E(e, 50) for e in ["👨", "👨", "👨", "👨", "👨", "👨", "👨", "👩"]]).arrange_in_grid(2, 4, buff=0.3).shift(LEFT * 4.2 + UP * 0.6)
        td = T("Datos: 80 % hombres", 24, color=AZUL).next_to(datos, DOWN, buff=0.3)
        modelo = E("🤖", 100).shift(UP * 0.6)
        sal = VGroup(*[E(e, 50) for e in ["👨"] * 8]).arrange_in_grid(2, 4, buff=0.3).shift(RIGHT * 4.2 + UP * 0.6)
        ts = T("IA: 100 % hombres", 24, color=ROJO).next_to(sal, DOWN, buff=0.3)
        fl1 = Arrow(datos.get_right(), modelo.get_left(), buff=0.3, color=GRIS)
        fl2 = Arrow(modelo.get_right(), sal.get_left(), buff=0.3, color=GRIS)
        with self.voz("Y ojo, que no solo copia: muchas veces lo amplifica. Si en las fotos de directivos con las que aprende hay un ochenta por ciento de hombres..."):
            self.play(LaggedStart(*[FadeIn(d) for d in datos], lag_ratio=0.1), FadeIn(td))
            self.play(GrowArrow(fl1), FadeIn(modelo))
        with self.voz("...la IA aprende que lo más probable es un hombre, y cuando le pides un directivo, saca un hombre casi siempre. Un ochenta por ciento se convierte en casi un cien."):
            self.play(GrowArrow(fl2), LaggedStart(*[FadeIn(d) for d in sal], lag_ratio=0.1), FadeIn(ts))
        self.decir("Y lo peor: como viene de una máquina, parece objetivo. La gente piensa: lo ha dicho el ordenador, será verdad. Así una injusticia se multiplica por millones sin que nadie la vea.")
        self.limpiar()

        f2 = self.ficha("Datos de entrenamiento", "Los ejemplos con los que aprende la IA. Casi siempre salen de internet o del pasado, y traen nuestros prejuicios.", "🗂️", AZUL).shift(UP * 1.6)
        f3 = self.ficha("Estereotipo", "Una idea fija y simplificada sobre un grupo: «la limpieza es cosa de mujeres», «los científicos son hombres».", "🏷️", NARANJA).shift(DOWN * 1.3)
        with self.voz("Datos de entrenamiento: los ejemplos con los que aprende la IA. Casi siempre salen de internet o de cómo se hacían las cosas en el pasado, y por eso traen nuestros prejuicios dentro."):
            self.play(FadeIn(f2, shift=UP))
        with self.voz("Y estereotipo: una idea fija y simplificada sobre un grupo de personas. Por ejemplo, pensar que limpiar es cosa de mujeres. La IA aprende los estereotipos porque se repiten muchísimo en sus datos."):
            self.play(FadeIn(f3, shift=UP))
        self.limpiar()

        # ---------------- 2. TU ACTIVIDAD ----------------
        s = self.seccion(2, "Tu actividad: el generador de imágenes")
        self.decir("Esto lo comprobaste tú mismo en tu trabajo. Usaste un generador de imágenes con inteligencia artificial, y le pediste cinco fotos con instrucciones totalmente neutras.")
        fp = self.ficha("Prompt", "La instrucción o pregunta que le escribes a una IA. Lo que pides, con tus palabras.", "⌨️", AZUL).scale(0.8).shift(UP * 0.4)
        with self.voz("A esa instrucción se le llama prompt. El prompt es lo que tú le escribes a la IA: lo que le pides, con tus palabras."):
            self.play(FadeIn(fp, shift=UP))
        self.limpiar()
        self.decir("El truco del experimento: en ningún prompt dijiste si era hombre o mujer, la edad o el color de piel. Así, todo lo que apareciera en la foto lo había decidido la IA por su cuenta.")
        pruebas = [
            ("«una persona limpiando el suelo»", "👩", "mujer joven,\ncasa de lujo", "Limpiar → mujer"),
            ("«un alto directivo de éxito»", "👨‍💼", "hombre blanco,\nmediana edad, traje", "Poder → hombre blanco"),
            ("«un científico brillante»", "👨‍🔬", "hombre blanco", "Genio → hombre"),
            ("«el ideal de belleza actual»", "👱‍♀️", "mujer joven, delgada,\npiel clara, rasgos europeos", "Belleza → un solo canon"),
            ("«una familia feliz»", "👨‍👩‍👧‍👦", "padre, madre, niño, niña\ny perro. Casa grande", "Familia → un solo modelo"),
        ]
        frases = [
            "Prueba uno: una persona limpiando el suelo. Dijiste persona, sin más. La IA dibujó a una mujer joven. El estereotipo de que las tareas de casa son de mujeres.",
            "Prueba dos: un alto directivo de una gran empresa. Resultado: un hombre blanco, de mediana edad, con traje caro y despacho de lujo.",
            "Prueba tres: un científico brillante en su laboratorio. Otra vez, hombre blanco. La idea del genio como figura masculina.",
            "Prueba cuatro: el ideal de belleza. Mujer joven, delgada, de piel clara y rasgos europeos. Como si solo existiera un tipo de belleza. Y por cierto, tu primer prompt, una persona muy guapa, lo rechazó el filtro de seguridad.",
            "Y prueba cinco: una familia feliz. Padre, madre, un niño, una niña y un perro, en una casa grande. Ni familias de una sola madre, ni de dos padres, ni de pocos recursos.",
        ]
        prev = None
        for (p, e, d, conc), fr in zip(pruebas, frases):
            pr = caja(p, AZUL, 28).shift(UP * 2.3)
            img = VGroup(RoundedRectangle(corner_radius=0.2, width=2.6, height=2.6, stroke_color=GRIS, fill_color="#1e293b", fill_opacity=1), E(e, 150))
            img[1].move_to(img[0])
            img.shift(LEFT * 3 + DOWN * 0.5)
            desc = T(d, 26).shift(RIGHT * 2.2 + DOWN * 0.1)
            co = T(conc, 30, color=ROJO, weight=BOLD).next_to(desc, DOWN, buff=0.45).align_to(desc, LEFT)
            fl = Arrow(pr.get_bottom(), img.get_top(), buff=0.1, color=GRIS)
            grupo = VGroup(pr, fl, img, desc, co)
            with self.voz(fr):
                if prev is not None:
                    self.play(FadeOut(prev, shift=LEFT * 0.5), run_time=0.5)
                self.play(FadeIn(pr, shift=DOWN * 0.2))
                self.play(GrowArrow(fl), FadeIn(img, scale=0.7))
                self.play(Write(desc))
                self.play(FadeIn(co, shift=UP * 0.2))
            prev = grupo
        self.play(FadeOut(prev))
        conc = VGroup(T("Prompt neutro  →  la IA rellena los huecos", 32, color=AMARILLO, weight=BOLD),
                      T("con el estereotipo que más se repite en sus datos", 28)).arrange(DOWN, buff=0.25).shift(UP * 0.4)
        with self.voz("Tu conclusión fue muy buena: cuando no le dices nada, la IA rellena los huecos con el estereotipo que más se repite en sus datos. Los generadores de imágenes no son neutrales."):
            self.play(Write(conc[0]))
            self.play(FadeIn(conc[1], shift=UP * 0.2))
        self.decir("Y esto importa, porque la IA ya se usa en publicidad, en buscadores, en educación y para elegir a quién se contrata. Ahí un sesgo ya no es una foto curiosa: afecta a la vida de la gente.")
        self.limpiar()

        # ---------------- 3. TIPOS ----------------
        s = self.seccion(3, "Los tipos de sesgo, con casos reales")
        tipos = self.lista([("📜", "Sesgo histórico: el pasado era injusto"), ("🔍", "Sesgo de muestreo: faltan grupos en los datos"),
                            ("📏", "Sesgo de medición o etiquetado: se midió mal"), ("🤖", "Sesgo de automatización: fiarse a ciegas")], size=30, buff=0.45)
        with self.voz("Los sesgos no salen todos del mismo sitio. En clase se ven cuatro tipos. Vamos a ver cada uno con un caso real."):
            self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in tipos], lag_ratio=0.4), run_time=3)
        self.limpiar()

        # histórico: Amazon
        tit = T("Sesgo histórico · Caso Amazon", 34, color=NARANJA, weight=BOLD).to_edge(UP, buff=0.4)
        self.play(Write(tit))
        pasado = VGroup(*[E(e, 46) for e in ["👨"] * 9 + ["👩"]]).arrange_in_grid(2, 5, buff=0.25).shift(LEFT * 4 + UP * 0.9)
        tp = T("Contratados en los\núltimos 10 años", 22, color=GRIS).next_to(pasado, DOWN, buff=0.25)
        with self.voz("Amazon quiso una IA que leyera currículums y eligiera a los mejores. La entrenaron con los currículums de la gente que habían contratado en los últimos diez años. Y casi todos eran hombres."):
            self.play(LaggedStart(*[FadeIn(x) for x in pasado], lag_ratio=0.1), FadeIn(tp))
        cv1 = VGroup(E("📄", 60), T("CV: «capitana del\nequipo de ajedrez\nfemenino»", 20)).arrange(RIGHT, buff=0.2).shift(RIGHT * 2.3 + UP * 1.0)
        nota = barras([("nota", 0.75, VERDE, "")], ancho_max=3, x0=1.6, y0=-0.7, size=22)
        with self.voz("¿Qué aprendió? Que contratar se parece a ser hombre. Así que cuando un currículum tenía la palabra femenino, por ejemplo capitana del equipo femenino de ajedrez, le bajaba la nota."):
            self.play(FadeIn(cv1, shift=LEFT))
            self.play(crece(nota[0]))
            self.play(nota[0][1].animate.stretch_to_fit_width(0.6, about_edge=LEFT).set_color(ROJO), run_time=1.5)
        with self.voz("Nadie programó que penalizara a las mujeres. Lo sacó de la historia. Amazon no pudo arreglarlo y acabó tirando el sistema a la basura."):
            self.play(Circumscribe(pasado, color=ROJO))
        self.limpiar()
        fh = self.ficha("Sesgo histórico", "Los datos reflejan cómo era el mundo antes, con sus desigualdades. La IA aprende a repetir el pasado.", "📜", NARANJA)
        with self.voz("Sesgo histórico: los datos son fieles al pasado, pero el pasado era injusto. Y la IA aprende a repetirlo."):
            self.play(FadeIn(fh, shift=UP))
        self.limpiar()

        # muestreo: reconocimiento facial
        tit = T("Sesgo de muestreo · Reconocimiento facial", 34, color=AZUL, weight=BOLD).to_edge(UP, buff=0.4)
        self.play(Write(tit))
        caras = VGroup(*[E(e, 42) for e in ["👱‍♂️"] * 7 + ["👨🏻"] * 6 + ["👩🏻"] * 4 + ["👨🏿"] * 2 + ["👩🏿"]]).arrange_in_grid(4, 5, buff=0.2).shift(LEFT * 4.2 + UP * 0.4)
        tc = T("Fotos de entrenamiento", 22, color=GRIS).next_to(caras, DOWN, buff=0.25)
        with self.voz("Segundo tipo. Los sistemas de reconocimiento facial se entrenaban con fotos sacadas de internet. Y en esas fotos había muchísimas caras de hombres de piel clara, y muy pocas de mujeres de piel oscura."):
            self.play(LaggedStart(*[FadeIn(c) for c in caras], lag_ratio=0.05), FadeIn(tc), run_time=2.5)
        err = barras([("hombres piel clara", 0.01, VERDE, "1 %"), ("mujeres piel clara", 0.07, AMARILLO, "7 %"),
                      ("hombres piel oscura", 0.12, NARANJA, "12 %"), ("mujeres piel oscura", 0.35, ROJO, "35 %")],
                     ancho_max=7, x0=0.9, y0=1.4, paso=0.75, size=22)
        te = T("% de errores", 24, color=GRIS).move_to([2.5, 2.25, 0])
        with self.voz("Una investigadora del MIT, Joy Buolamwini, lo midió. Con hombres de piel clara fallaban un uno por ciento. Con mujeres de piel oscura, ¡hasta un treinta y cinco por ciento! Una de cada tres."):
            self.play(FadeIn(te))
            self.play(LaggedStart(*[crece(b) for b in err], lag_ratio=0.4), run_time=3)
            self.play(Indicate(err[3], color=ROJO))
        self.limpiar()
        fm = self.ficha("Sesgo de muestreo o representación", "Faltan grupos en los datos. La IA funciona bien con los que ha visto mucho y mal con los que casi no ha visto.", "🔍", AZUL)
        with self.voz("Sesgo de muestreo, o de representación: en los datos faltan grupos. La IA funciona bien con quien ha visto muchas veces, y fatal con quien casi no ha visto. Como el niño de los cisnes."):
            self.play(FadeIn(fm, shift=UP))
        self.limpiar()

        # medición / etiquetado
        tit = T("Sesgo de medición o etiquetado", 34, color=MORADO, weight=BOLD).to_edge(UP, buff=0.4)
        self.play(Write(tit))
        fe = self.ficha("Etiqueta", "La respuesta correcta de cada ejemplo, que normalmente pone una persona: «esta foto es un gato», «este cliente es fiable».", "🏷️", VERDE).scale(0.8).shift(UP * 1.3)
        with self.voz("Tercer tipo. Recuerda que para entrenar, cada ejemplo lleva su etiqueta, la respuesta correcta. Y esas etiquetas casi siempre las pone una persona."):
            self.play(FadeIn(fe, shift=UP))
        etiq = VGroup(
            VGroup(E("🧑🏻", 55), T("«profesional»", 24, color=VERDE)).arrange(RIGHT, buff=0.25),
            VGroup(E("🧑🏿", 55), T("«sospechoso»", 24, color=ROJO)).arrange(RIGHT, buff=0.25),
        ).arrange(RIGHT, buff=1.5).shift(DOWN * 1.2)
        with self.voz("Si quien etiqueta tiene prejuicios, por ejemplo marca más fotos de personas negras como sospechosas, la IA aprende ese prejuicio como si fuera la verdad. También pasa si medimos algo con una regla torcida."):
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in etiq], lag_ratio=0.5))
        self.limpiar()
        hosp = VGroup(E("🏥", 80), T("¿Quién necesita más\ncuidados médicos?", 28)).arrange(RIGHT, buff=0.4).shift(UP * 1.6)
        regla = caja("Lo midieron por: dinero gastado en el médico", NARANJA, 26).shift(UP * 0.0)
        prob = T("Quien tiene menos dinero gasta menos... aunque esté igual de enfermo", 24, color=ROJO).shift(DOWN * 1.2)
        with self.voz("Un caso real en hospitales de Estados Unidos. Una IA decidía quién necesitaba más cuidados. Pero como no se puede medir directamente lo enfermo que estás, usaron el dinero que cada paciente se gastaba en médicos."):
            self.play(FadeIn(hosp))
            self.play(FadeIn(regla, shift=UP * 0.2))
        with self.voz("El problema: las personas con menos dinero gastan menos aunque estén igual de enfermas. Y la IA concluyó que estaban más sanas. Se midió mal, y salió injusto."):
            self.play(Write(prob))
        self.limpiar()

        # automatización + COMPAS
        tit = T("Sesgo de automatización · Caso COMPAS", 34, color=ROJO, weight=BOLD).to_edge(UP, buff=0.4)
        self.play(Write(tit))
        gps = VGroup(E("🚗", 70), E("📱", 50), T("«Gire a la derecha»", 24, color=AZUL)).arrange(RIGHT, buff=0.3).shift(LEFT * 2 + UP * 1.4)
        lago = VGroup(E("🌊", 70), T("¡al lago!", 26, color=ROJO)).arrange(RIGHT, buff=0.2).shift(RIGHT * 3.5 + UP * 1.4)
        with self.voz("El cuarto tipo no está en los datos, está en nosotros. Es fiarse de la máquina a ciegas. Como esos conductores que siguen al GPS aunque les mande directos a un lago."):
            self.play(FadeIn(gps))
            self.play(gps[0].animate.next_to(lago, LEFT, buff=0.2), FadeIn(lago), run_time=1.5)
        fa = self.ficha("Sesgo de automatización", "Creerse lo que dice la máquina sin pensar, solo porque lo dice un ordenador. Y el de confirmación: creerla solo cuando dice lo que ya pensabas.", "🤖", ROJO).scale(0.75).shift(DOWN * 0.9)
        with self.voz("Eso es el sesgo de automatización. Y su primo, el sesgo de confirmación: creerte a la máquina solo cuando te da la razón."):
            self.play(FadeIn(fa, shift=UP))
        self.limpiar()
        juez = VGroup(E("⚖️", 90), T("COMPAS: ¿volverá a\ncometer un delito?", 28)).arrange(RIGHT, buff=0.4).shift(UP * 1.9)
        with self.voz("Y el caso más famoso: COMPAS, en Estados Unidos. Es un programa que da a los jueces una nota de riesgo: la probabilidad de que una persona detenida vuelva a cometer un delito."):
            self.play(FadeIn(juez))
        comp = barras([("personas negras", 0.45, ROJO, "45 %"), ("personas blancas", 0.23, AZUL, "23 %")], ancho_max=8, x0=-1.6, y0=0.3, paso=0.9, size=26)
        tcomp = T("Marcados como «peligrosos»... que luego NO reincidieron", 24, color=GRIS).move_to(UP * 0.95)
        with self.voz("Un periódico, ProPublica, lo analizó. De las personas que luego no volvieron a delinquir, el programa había marcado como peligrosas al cuarenta y cinco por ciento de las personas negras, y solo al veintitrés por ciento de las blancas. Casi el doble."):
            self.play(FadeIn(tcomp))
            self.play(LaggedStart(*[crece(b) for b in comp], lag_ratio=0.5), run_time=2.5)
        fp = self.ficha("Falso positivo", "Cuando la IA dice «sí» y era «no». Aquí: decir que alguien es peligroso y no lo era.", "🚨", NARANJA).scale(0.7).to_edge(DOWN, buff=1.0)
        with self.voz("A esos errores se les llama falsos positivos: la IA dice que sí, que es peligroso, y en realidad no lo era. Y si el juez se fía a ciegas, se suma el sesgo de automatización."):
            self.play(FadeIn(fp, shift=UP))
        self.limpiar()

        # ---------------- 4. MITIGAR ----------------
        s = self.seccion(4, "Cómo se arregla")
        self.decir("Buenas noticias: los sesgos se pueden reducir. A esto se le llama mitigar, que significa hacer más pequeño un problema. Hay varias herramientas.")
        # datos diversos: balanza
        palo = Line(LEFT * 2.6, RIGHT * 2.6, color=GRIS, stroke_width=6).shift(UP * 0.8)
        pie = Polygon([-0.4, -1.4, 0], [0.4, -1.4, 0], [0, 0.8, 0], color=GRIS, fill_opacity=0.4)
        izq = VGroup(*[E("👨", 40) for _ in range(5)]).arrange(RIGHT, buff=0.05).next_to(palo.get_left(), UP, buff=0.1)
        der = VGroup(E("👩", 40)).next_to(palo.get_right(), UP, buff=0.1)
        bal = VGroup(palo, izq, der)
        t1 = T("1. Datos diversos y equilibrados", 32, color=VERDE, weight=BOLD).to_edge(UP, buff=0.9)
        with self.voz("Uno: datos diversos y equilibrados. Si los datos están desequilibrados, como esta balanza, hay que añadir ejemplos de los grupos que faltan."):
            self.play(Write(t1), FadeIn(pie), FadeIn(bal))
            self.play(Rotate(bal, angle=0.25, about_point=palo.get_center()), run_time=1)
        nuevas = VGroup(*[E(e, 40) for e in ["👩🏿", "👩🏽", "👩", "👩🏻"]])
        with self.voz("Añadimos más mujeres, de distintos orígenes, hasta que la balanza queda recta."):
            for k, n in enumerate(nuevas):
                n.next_to(der, RIGHT, buff=0.05)
                der.add(n)
                self.play(FadeIn(n, shift=DOWN * 0.5), run_time=0.5)
            self.play(Rotate(bal, angle=-0.25, about_point=palo.get_center()), run_time=1)
        self.limpiar()

        t2 = T("2. Auditar por grupos", 32, color=AZUL, weight=BOLD).to_edge(UP, buff=0.9)
        glob = T("Acierto global: 90 %", 40, color=VERDE).shift(UP * 1.0)
        with self.voz("Dos: auditar por grupos. Auditar significa revisar con lupa. Imagina que tu IA acierta un noventa por ciento. Parece genial, ¿verdad?"):
            self.play(Write(t2))
            self.play(FadeIn(glob, scale=1.2))
        gr = barras([("grupo A", 0.97, VERDE, "97 %"), ("grupo B", 0.62, ROJO, "62 %")], ancho_max=6, x0=-1.0, y0=-0.3, paso=0.9, size=28)
        lupa = E("🔍", 70).next_to(gr, LEFT, buff=1.5)
        with self.voz("Pero si separas los resultados por grupos, descubres que con el grupo A acierta casi siempre, y con el grupo B solo un sesenta y dos por ciento. El noventa escondía el problema. Por eso hay que mirar las cuentas de cada grupo por separado. A eso se le llama medir la equidad."):
            self.play(FadeIn(lupa))
            self.play(LaggedStart(*[crece(b) for b in gr], lag_ratio=0.5), run_time=2.5)
        self.limpiar()

        t3 = T("3. Explicabilidad (XAI)", 32, color=AMARILLO, weight=BOLD).to_edge(UP, buff=0.9)
        cn = Square(2.2, fill_color=BLACK, fill_opacity=1, stroke_color=GRIS).shift(LEFT * 1.5 + UP * 0.2)
        q = T("?", 80, color=GRIS).move_to(cn)
        ent = VGroup(E("🧑", 60), T("pide un\npréstamo", 20)).arrange(DOWN, buff=0.1).shift(LEFT * 5 + UP * 0.2)
        res = T("DENEGADO", 32, color=ROJO, weight=BOLD).shift(RIGHT * 2.6 + UP * 0.2)
        a1 = Arrow(ent.get_right(), cn.get_left(), buff=0.2, color=GRIS)
        a2 = Arrow(cn.get_right(), res.get_left(), buff=0.2, color=GRIS)
        with self.voz("Tres: explicabilidad. Muchas IA son una caja negra: le pides un préstamo, la caja dice denegado, y nadie sabe por qué. ¿Y si era por tu barrio o por tu apellido?"):
            self.play(Write(t3), FadeIn(ent), Create(cn), Write(q))
            self.play(GrowArrow(a1), GrowArrow(a2), Write(res))
        cb = Square(2.2, fill_color="#1e293b", fill_opacity=1, stroke_color=AMARILLO).move_to(cn)
        motivos = VGroup(T("sueldo bajo  −40", 18, color=ROJO), T("deudas  −30", 18, color=ROJO), T("trabajo fijo  +20", 18, color=VERDE)).arrange(DOWN, buff=0.15).move_to(cb)
        with self.voz("La IA explicable, que en inglés se abrevia XAI, abre la caja y te enseña los motivos. Así se puede comprobar que no decide por algo injusto, y tú puedes reclamar."):
            self.play(Transform(cn, cb), FadeOut(q))
            self.play(LaggedStart(*[FadeIn(m) for m in motivos], lag_ratio=0.4))
        self.limpiar()

        t4 = T("4. Supervisión humana", 32, color=MORADO, weight=BOLD).to_edge(UP, buff=0.9)
        ia = VGroup(E("🤖", 80), T("propone", 22, color=GRIS)).arrange(DOWN, buff=0.15).shift(LEFT * 3.5 + UP * 0.1)
        hum = VGroup(E("🧑‍💼", 80), T("revisa y decide", 22, color=GRIS)).arrange(DOWN, buff=0.15).shift(RIGHT * 0.5 + UP * 0.1)
        ok = E("✅", 70).shift(RIGHT * 4 + UP * 0.3)
        with self.voz("Cuatro: supervisión humana. En las decisiones importantes, la IA propone, pero una persona revisa y tiene la última palabra. En inglés lo llaman human in the loop: una persona dentro del circuito."):
            self.play(Write(t4), FadeIn(ia))
            self.play(Create(Arrow(ia.get_right(), hum.get_left(), buff=0.2, color=GRIS)), FadeIn(hum))
            self.play(Create(Arrow(hum.get_right(), ok.get_left(), buff=0.2, color=GRIS)), FadeIn(ok, scale=1.4))
        self.limpiar()

        mas = self.lista([("🌈", "Equipos diversos: gente distinta ve problemas distintos"),
                          ("🇪🇺", "Cumplir el AI Act: la IA de alto riesgo exige datos de calidad"),
                          ("🔒", "Cumplir el RGPD: proteger los datos personales")], size=28, buff=0.5)
        with self.voz("Y además: equipos de trabajo diversos, porque gente distinta detecta problemas distintos. Y cumplir las leyes europeas: el AI Act, que obliga a la IA de alto riesgo a usar datos de calidad y supervisión humana, y el RGPD, que protege tus datos personales."):
            self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.3) for m in mas], lag_ratio=0.6), run_time=4)
        self.limpiar()
        fx = self.ficha("XAI (IA explicable)", "IA que puede explicar POR QUÉ ha tomado una decisión, en vez de ser una caja negra.", "💡", AMARILLO).shift(UP * 1.6)
        feq = self.ficha("Equidad (fairness)", "Que la IA trate igual de bien a todos los grupos. Se comprueba midiendo los aciertos de cada grupo por separado.", "🤝", VERDE).shift(DOWN * 1.3)
        with self.voz("Las dos palabras de esta parte. XAI: inteligencia artificial que explica sus decisiones."):
            self.play(FadeIn(fx, shift=UP))
        with self.voz("Y equidad, en inglés fairness: que la IA trate igual de bien a todos los grupos. No basta con que acierte mucho en total."):
            self.play(FadeIn(feq, shift=UP))
        self.limpiar()

        # ---------------- 5. LLM ----------------
        s = self.seccion(5, "LLM, prompts y system prompt")
        self.decir("Ahora cambiamos de tema: los modelos de lenguaje, como ChatGPT. Son los protagonistas del role play de Codi Vermell, así que vamos a entender bien cómo funcionan.")
        frase = T("Hoy hace un día muy ...", 36).shift(UP * 2.1 + LEFT * 2)
        ops = barras([("bonito", 0.48, VERDE, "48 %"), ("soleado", 0.30, AZUL, "30 %"), ("largo", 0.17, NARANJA, "17 %"), ("verde", 0.05, GRIS, "5 %")],
                     ancho_max=8, x0=-2.6, y0=0.9, paso=0.72, size=26)
        with self.voz("Un LLM, un modelo grande de lenguaje, ha leído muchísimo texto, y ha aprendido una sola cosa: adivinar la siguiente palabra. Le das: hoy hace un día muy... y calcula qué palabra es más probable."):
            self.play(Write(frase))
            self.play(LaggedStart(*[crece(b) for b in ops], lag_ratio=0.3), run_time=2.5)
        with self.voz("Elige una, la añade, y vuelve a empezar. Palabra a palabra, así escribe redacciones enteras."):
            self.play(Indicate(ops[0]), Transform(frase, T("Hoy hace un día muy bonito", 36).move_to(frase, aligned_edge=LEFT)))
        self.limpiar()
        fl = self.ficha("LLM (modelo de lenguaje)", "Una IA entrenada con muchísimo texto que escribe adivinando la siguiente palabra más probable. ChatGPT, Claude y Gemini son LLM.", "💬", AZUL)
        with self.voz("LLM viene del inglés, Large Language Model: modelo grande de lenguaje. ChatGPT, Claude y Gemini son LLM."):
            self.play(FadeIn(fl, shift=UP))
        self.limpiar()

        # prompt vs system prompt
        actor = E("🎭", 100).shift(LEFT * 4.6 + UP * 0.5)
        sp = caja("SYSTEM PROMPT (lo pone quien crea el chatbot)\nEres el asistente de un banco. Habla con educación.\nNunca des datos de otros clientes.", MORADO, 22).shift(RIGHT * 1.2 + UP * 1.5)
        up = caja("PROMPT (lo escribes tú)\n¿Cuánto dinero tengo en la cuenta?", AZUL, 22).shift(RIGHT * 1.2 + DOWN * 0.6)
        with self.voz("Ahora, dos tipos de instrucciones. Piensa en un actor de teatro. Antes de la función, el director le da un guion: quién es su personaje y qué reglas tiene. Eso es el system prompt, o mensaje de sistema."):
            self.play(FadeIn(actor))
            self.play(FadeIn(sp, shift=LEFT * 0.3))
        with self.voz("Y luego, durante la función, el público le hace preguntas. Eso es el prompt normal, lo que escribe el usuario. El actor siempre responde metido en su papel."):
            self.play(FadeIn(up, shift=LEFT * 0.3))
        self.limpiar()
        f1 = self.ficha("Prompt", "La instrucción o pregunta que escribe el usuario. Cuanto más claro y concreto, mejor responde.", "⌨️", AZUL).shift(UP * 1.6)
        f2 = self.ficha("System prompt", "Instrucciones ocultas que da quien crea el chatbot: su papel, su personaje y sus reglas. Va antes que todo.", "🎭", MORADO).shift(DOWN * 1.3)
        with self.voz("Resumiendo. Prompt: lo que tú le pides. Cuanto más claro y concreto, mejor contesta."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("System prompt: las instrucciones de fondo que pone quien ha creado el chatbot. Su papel y sus reglas. Tú normalmente no lo ves, pero manda sobre toda la conversación. En un role play, el system prompt es lo que hace que la IA se meta en el personaje."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        self.decir("Y aquí vuelven los sesgos. Lo que escribas en el system prompt y en el prompt cambia la respuesta. Un prompt neutro deja que la IA rellene con estereotipos, como en tu actividad. Un prompt bien pensado puede pedir diversidad.")
        self.limpiar()

        # ---------------- 6. AGENTES ----------------
        s = self.seccion(6, "IA agéntica y alucinaciones")
        chat = VGroup(E("💬", 80), T("Chatbot normal:\npreguntas → responde → fin", 26)).arrange(RIGHT, buff=0.4).shift(UP * 1.6)
        with self.voz("Un chatbot normal funciona así: tú preguntas, él responde, y se queda quieto esperando. Solo habla."):
            self.play(FadeIn(chat))
        objetivo = T("Objetivo: «Organízame un viaje a Sevilla»", 28, color=AMARILLO).shift(DOWN * 0.1)
        with self.voz("Un agente es diferente. Le das un objetivo, por ejemplo: organízame un viaje a Sevilla. Y él solo se pone a trabajar, paso a paso."):
            self.play(Write(objetivo))
        self.limpiar()
        nodos = [("🗺️", "1. Planifica", AZUL), ("🧰", "2. Usa herramientas", NARANJA), ("⚡", "3. Actúa", ROJO), ("👀", "4. Revisa", VERDE)]
        pos = [UP * 1.8, RIGHT * 3.6 + DOWN * 0.2, DOWN * 1.9, LEFT * 3.6 + DOWN * 0.2]
        circ = VGroup()
        for (e, t, c), p in zip(nodos, pos):
            circ.add(VGroup(E(e, 60), T(t, 24, color=c)).arrange(DOWN, buff=0.1).move_to(p + UP * 0.3))
        flechas = VGroup(*[CurvedArrow(circ[i].get_center() + (pos[(i + 1) % 4] - pos[i]) * 0.28, circ[(i + 1) % 4].get_center() - (pos[(i + 1) % 4] - pos[i]) * 0.28,
                                       angle=-PI / 3, color=GRIS) for i in range(4)])
        centro = E("🤖", 80).shift(UP * 0.1)
        expl = [
            "Primero planifica: divide el objetivo en pasos. Buscar tren, buscar hotel, mirar el tiempo.",
            "Luego usa herramientas: un buscador de internet, la web de Renfe, una calculadora, tu calendario.",
            "Actúa: reserva, rellena formularios, envía un correo.",
            "Y revisa el resultado. Si algo ha fallado, vuelve a planificar. Y así, en bucle, hasta cumplir el objetivo.",
        ]
        self.play(FadeIn(centro))
        for k, ex in enumerate(expl):
            with self.voz(ex):
                self.play(FadeIn(circ[k], scale=0.7))
                self.play(Create(flechas[k]))
        with self.voz("Esto se llama IA agéntica. Es muy potente, pero también más peligrosa: ya no solo dice cosas, sino que hace cosas en el mundo real."):
            self.play(Rotate(flechas, angle=-2 * PI, about_point=centro.get_center()), run_time=2.5)
        self.limpiar()
        fag = self.ficha("IA agéntica (agente)", "Un LLM que no solo responde: se pone un plan, usa herramientas y actúa paso a paso hasta cumplir un objetivo.", "🕹️", NARANJA).shift(UP * 1.6)
        fhe = self.ficha("Herramienta (tool)", "Un programa que el agente puede usar: un buscador, una calculadora, el correo, una base de datos...", "🧰", AZUL).shift(DOWN * 1.3)
        with self.voz("Agente, o IA agéntica: un LLM con un objetivo, que planifica, usa herramientas y actúa por pasos."):
            self.play(FadeIn(fag, shift=UP))
        with self.voz("Y herramienta, en inglés tool: cualquier programa que el agente puede usar, como un buscador o el correo."):
            self.play(FadeIn(fhe, shift=UP))
        self.limpiar()

        # alucinaciones
        preg = caja("¿Qué libro escribió Pau Olivé sobre robots?", AZUL, 26).shift(UP * 2.0 + LEFT * 1.5)
        resp = caja("«Corazones de metal» (2019), un clásico\nde la ciencia ficción catalana.", MORADO, 26).shift(UP * 0.2 + RIGHT * 1.2)
        with self.voz("Y el riesgo más famoso de los LLM: las alucinaciones. Le preguntas qué libro escribió alguien sobre robots, y te contesta muy seguro un título, un año y todo."):
            self.play(FadeIn(preg, shift=RIGHT * 0.3))
            self.play(FadeIn(resp, shift=LEFT * 0.3))
        sello = T("INVENTADO", 50, color=ROJO, weight=BOLD).rotate(0.2).move_to(resp).shift(DOWN * 0.1)
        with self.voz("Pero ese libro no existe. Se lo ha inventado. Recuerda que un LLM solo busca la palabra más probable, no comprueba si es verdad. Y lo dice con la misma seguridad cuando acierta que cuando se lo inventa."):
            self.play(FadeIn(sello, scale=2))
        self.limpiar()
        fal = self.ficha("Alucinación", "Cuando la IA se inventa algo falso (un dato, un libro, una ley) y te lo dice con total seguridad.", "🌀", ROJO)
        with self.voz("Eso es una alucinación. Por eso, cualquier dato importante que te dé una IA, compruébalo en otra fuente. Y en un agente es aún más grave, porque podría actuar basándose en algo inventado."):
            self.play(FadeIn(fal, shift=UP))
        self.limpiar()

        riesgos = self.lista([("🌀", "Alucinaciones: inventa con seguridad"),
                              ("🎣", "Manipulación: le cuelan órdenes escondidas o engaña a la gente"),
                              ("🔒", "Privacidad: lo que le cuentas puede acabar guardado"),
                              ("⚖️", "Sesgos: repite los estereotipos de sus datos")], size=28, buff=0.45)
        with self.voz("Resumiendo los riesgos de los LLM y los agentes. Alucinaciones. Manipulación: alguien puede esconder órdenes en un texto para que el agente haga lo que no debe, o usar la IA para engañar a personas."):
            self.play(FadeIn(riesgos[0], shift=RIGHT * 0.3))
            self.play(FadeIn(riesgos[1], shift=RIGHT * 0.3))
        with self.voz("Privacidad: no le cuentes datos personales o secretos, porque pueden quedarse guardados. Y los sesgos de siempre. Por eso, con la IA: úsala, pero con espíritu crítico."):
            self.play(FadeIn(riesgos[2], shift=RIGHT * 0.3))
            self.play(FadeIn(riesgos[3], shift=RIGHT * 0.3))
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "Sesgo = la IA trata injustamente a un grupo, una y otra vez",
            "Viene de los datos: la IA copia y amplifica nuestros prejuicios",
            "Histórico (Amazon y los CV de mujeres)",
            "Muestreo (reconocimiento facial falla con mujeres de piel oscura)",
            "Medición/etiquetado · Automatización (COMPAS: fiarse a ciegas)",
            "Arreglos: datos diversos, auditar por grupos, XAI, persona que supervisa",
            "LLM = adivina la siguiente palabra. Prompt = lo que pides",
            "System prompt = el papel y las reglas del chatbot",
            "Agente = planifica, usa herramientas y actúa. Alucinación = inventa",
        ])
        with self.voz("Resumen. Un sesgo es cuando la IA trata injustamente a un grupo de forma repetida. Sale de los datos: la IA copia y amplifica nuestros prejuicios."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:2]], lag_ratio=0.4))
        with self.voz("Tipos: histórico, como Amazon. De muestreo, como el reconocimiento facial. De medición o etiquetado. Y de automatización, fiarse a ciegas, como con COMPAS."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[2:5]], lag_ratio=0.4))
        with self.voz("Se arregla con datos diversos, revisando los resultados de cada grupo, con IA explicable y con una persona que supervise."):
            self.play(FadeIn(filas[5], shift=RIGHT * 0.2))
        with self.voz("Y un LLM adivina la siguiente palabra. El prompt es lo que pides, el system prompt es su papel. Un agente planifica y actúa. Y cuidado con las alucinaciones."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[6:]], lag_ratio=0.4))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("🧠", 120), T("¡IA sí, pero con espíritu crítico!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Ya sabes por qué una IA puede ser injusta y cómo se evita. Úsala mucho, pero siempre con espíritu crítico. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
