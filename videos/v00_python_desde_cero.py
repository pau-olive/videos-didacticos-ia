from base import *



def codigo(lineas, size=24, color="#e2e8f0"):
    """Bloque de código. La sangría (espacios iniciales) se coloca a mano para que se vea siempre."""
    cw = Text("M" * 20, font=MONO, font_size=size).width / 20
    filas = VGroup()
    for l in lineas:
        txt = l.strip() or " "
        t = Text(txt, font=MONO, font_size=size, color=color)
        t.ind = len(l) - len(l.lstrip(" ")) if l.strip() else 0
        filas.add(t)
    filas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    for t in filas:
        t.shift(RIGHT * t.ind * cw)
    caja = RoundedRectangle(corner_radius=0.2, width=filas.width + 0.6, height=filas.height + 0.5,
                            fill_color="#020617", fill_opacity=1, stroke_color=GRIS, stroke_width=1.5).move_to(filas)
    return VGroup(caja, filas)


def salida(lineas, size=24):
    """Lo que el ordenador escribe en pantalla (la salida)."""
    filas = VGroup(*[Text(l or " ", font=MONO, font_size=size, color=VERDE) for l in lineas]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    caja = RoundedRectangle(corner_radius=0.15, width=max(filas.width + 0.5, 2.5), height=filas.height + 0.4,
                            fill_color="#052e16", fill_opacity=1, stroke_color=VERDE, stroke_width=1.5).move_to(filas)
    tit = T("salida", 18, color=VERDE).next_to(caja, UP, buff=0.06, aligned_edge=LEFT)
    return VGroup(caja, filas, tit)


def marca(fila, color=AMARILLO):
    return SurroundingRectangle(fila, color=color, buff=0.08, stroke_width=3)


def C(texto, size=28, color="#e2e8f0"):
    return Text(texto, font=MONO, font_size=size, color=color)


def caja_var(nombre, valor, color=AZUL, size=30):
    """Una variable: una caja con una etiqueta (el nombre) y algo dentro (el valor)."""
    v = C(valor, size, WHITE)
    r = RoundedRectangle(corner_radius=0.12, width=max(1.5, v.width + 0.5), height=1.2,
                         color=color, fill_color="#1e293b", fill_opacity=1, stroke_width=4)
    v.move_to(r)
    etq = VGroup(T(nombre, 24, color=FONDO, weight=BOLD))
    fondo = RoundedRectangle(corner_radius=0.08, width=etq.width + 0.3, height=etq.height + 0.18,
                             fill_color=color, fill_opacity=1, stroke_width=0).move_to(etq)
    etiqueta = VGroup(fondo, etq).next_to(r, UP, buff=0.08)
    return VGroup(r, etiqueta, v)


def cambia_valor(scene, caja, nuevo, rt=0.8):
    """Saca el valor viejo de la caja (se va hacia arriba) y mete el nuevo (cae desde arriba)."""
    viejo = caja[2]
    n = C(nuevo, 30, WHITE).move_to(caja[0])
    scene.play(FadeOut(viejo, shift=UP * 0.6), FadeIn(n, shift=DOWN * 0.6), run_time=rt)
    caja.remove(viejo)
    caja.add(n)


class Video(Clase):
    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("MP3 · Programació d'IA  ·  Vídeo de repaso", "Python desde cero: el lenguaje", "🐍")
        self.decir("Hola Pau. Este es el primer vídeo de todos, el número cero. Vamos a aprender Python desde el principio, como si no hubieras programado nunca.")
        self.decir("Todo lo que veas en el resto del curso, los datos, los modelos, las redes neuronales, está escrito en Python. Así que esto es la base de todo.")
        self.limpiar()

        mapa = self.lista([
            ("🧑‍🍳", "1. ¿Qué es programar?"),
            ("🐍", "2. Python, Jupyter y Google Colab"),
            ("📦", "3. print y variables"),
            ("🔢", "4. Tipos de datos y operaciones"),
            ("🚃", "5. Listas y diccionarios"),
            ("🚦", "6. Decidir: if, elif, else"),
            ("🔁", "7. Repetir: bucles for y while"),
            ("🧃", "8. Funciones"),
            ("🧰", "9. import y las librerías de IA"),
            ("🐛", "10. Errores y try / except"),
        ], size=26, buff=0.18)
        if mapa.height > 5.8:
            mapa.scale_to_fit_height(5.8)
        mapa.move_to(UP * 0.5)
        with self.voz("Este es el plan: diez pasos cortitos. Cada palabra rara que salga, te la explico con un ejemplo de la vida normal."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.12), run_time=3.5)
        self.limpiar()

        # ---------------- 1. PROGRAMAR ----------------
        s = self.seccion(1, "¿Qué es programar?")
        receta = VGroup(
            T("Receta: tortilla", 30, color=AMARILLO, weight=BOLD),
            T("1. Casca 3 huevos", 28),
            T("2. Bátelos", 28),
            T("3. Echa sal", 28),
            T("4. Al fuego 5 minutos", 28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        papel = RoundedRectangle(corner_radius=0.2, width=receta.width + 0.7, height=receta.height + 0.6,
                                 fill_color="#fef3c7", fill_opacity=0.12, stroke_color=AMARILLO).move_to(receta)
        rec = VGroup(papel, receta).shift(LEFT * 3.3 + UP * 0.2)
        robot = E("🤖", 130).shift(RIGHT * 3 + UP * 0.6)
        with self.voz("Programar es escribir una receta para el ordenador. Una lista de pasos, en orden, que él va a seguir al pie de la letra."):
            self.play(FadeIn(papel), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in receta], lag_ratio=0.3), run_time=2.5)
            self.play(FadeIn(robot, scale=0.5))
        dibujos = [E("🥚", 60), E("🥣", 60), E("🧂", 60), E("🍳", 60)]
        m = None
        with self.voz("El ordenador es como un cocinero muy rápido y muy obediente. Lee el paso uno, lo hace. Lee el paso dos, lo hace. Y así hasta el final."):
            for i, d in enumerate(dibujos):
                d.next_to(robot, DOWN, buff=0.3)
                nm = marca(receta[i + 1])
                if m is None:
                    m = nm
                    self.play(Create(m), FadeIn(d, scale=0.5), run_time=0.8)
                else:
                    self.play(Transform(m, nm), FadeTransform(dibujos[i - 1], d), run_time=0.8)
        with self.voz("Pero ojo: es muy literal. Si la receta dice «casca tres huevos» y no dice «quita las cáscaras», se las echa a la tortilla. Hace exactamente lo que pones, ni más ni menos."):
            self.play(Indicate(receta[1], color=ROJO))
            self.play(Wiggle(robot))
        self.limpiar()
        f1 = self.ficha("Programa (o código)", "Una receta de instrucciones para el ordenador. Cada línea es una orden.", "📜", AZUL).shift(UP * 1.6)
        f2 = self.ficha("Lenguaje de programación", "El idioma en el que escribes esa receta para que el ordenador la entienda.", "🗣️", VERDE).shift(DOWN * 1.4)
        with self.voz("Dos palabras. Programa, o código: es esa receta. Cada línea es una orden, que también se llama instrucción."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y lenguaje de programación: el idioma en el que escribes la receta. El ordenador por dentro solo entiende ceros y unos, así que necesitamos un idioma intermedio que entendamos los dos."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        persona = VGroup(E("🧑", 90), T("Tú", 26)).arrange(DOWN).shift(LEFT * 5)
        py = VGroup(C('print("Hola")', 30, AMARILLO), T("Python", 24, color=GRIS)).arrange(DOWN).shift(LEFT * 1.2)
        bits = VGroup(C("01101000 01101111", 26, VERDE), C("01101100 01100001", 26, VERDE), T("ceros y unos", 24, color=GRIS)).arrange(DOWN).shift(RIGHT * 3.6)
        f_a = Arrow(persona.get_right(), py.get_left(), buff=0.2, color=GRIS)
        f_b = Arrow(py.get_right(), bits.get_left(), buff=0.2, color=GRIS)
        with self.voz("Tú escribes en Python, que se parece bastante al inglés. Y Python se encarga de traducirlo a ceros y unos, que es lo que entiende la máquina."):
            self.play(FadeIn(persona))
            self.play(GrowArrow(f_a), FadeIn(py, shift=RIGHT))
            self.play(GrowArrow(f_b), FadeIn(bits, shift=RIGHT))
        lin = codigo(["print(\"Paso 1\")", "print(\"Paso 2\")", "print(\"Paso 3\")"], 28).shift(DOWN * 0.1)
        self.limpiar()
        flecha = Arrow(LEFT, RIGHT, color=AMARILLO, stroke_width=6).scale(0.5)
        with self.voz("Y una regla de oro: Python lee el código de arriba abajo, línea a línea, igual que tú lees un libro. Primero la primera, luego la segunda, luego la tercera."):
            self.play(FadeIn(lin))
            flecha.next_to(lin[1][0], LEFT, buff=0.4)
            self.play(FadeIn(flecha))
            for k in (1, 2):
                self.play(flecha.animate.next_to(lin[1][k], LEFT, buff=0.4), run_time=0.7)
        self.limpiar()

        # ---------------- 2. PYTHON, JUPYTER, COLAB ----------------
        s = self.seccion(2, "Python, Jupyter y Google Colab")
        serp = E("🐍", 110).shift(LEFT * 5 + UP * 1)
        with self.voz("Hay muchos lenguajes de programación: Java, C, JavaScript... ¿Por qué en inteligencia artificial casi todo el mundo usa Python? Por tres motivos."):
            self.play(FadeIn(serp, scale=0.5))
        java = codigo(["public class Hola {", "  public static void main(String[] a) {", "    System.out.println(\"Hola\");", "  }", "}"], 20).shift(LEFT * 0.4 + UP * 0.9)
        tj = T("Java", 26, color=NARANJA).next_to(java, UP, buff=0.15)
        pyc = codigo(["print(\"Hola\")"], 24).next_to(java, RIGHT, buff=0.6)
        tp = T("Python", 26, color=VERDE).next_to(pyc, UP, buff=0.15)
        with self.voz("Uno: es fácil de leer. Mira: para escribir «Hola» en pantalla, en Java necesitas cinco líneas. En Python, una."):
            self.play(FadeIn(java), FadeIn(tj))
            self.play(FadeIn(pyc), FadeIn(tp))
        mot = self.lista([("🧰", "Tiene librerías para todo (NumPy, pandas, Keras...)"),
                          ("👥", "Una comunidad enorme: todo está en internet")], size=28).shift(DOWN * 1.6)
        with self.voz("Dos: tiene librerías para todo. Una librería es código que ya ha escrito otra persona y que tú puedes usar. Lo vemos en el paso nueve."):
            self.play(FadeIn(mot[0], shift=UP * 0.3))
        with self.voz("Y tres: lo usa tantísima gente que cualquier duda que tengas, alguien ya la ha preguntado en internet."):
            self.play(FadeIn(mot[1], shift=UP * 0.3))
        self.limpiar()

        self.decir("¿Y dónde se escribe Python? En clase usáis cuadernos. Se llaman Jupyter Notebook, o su versión en internet, Google Colab.")
        hoja = RoundedRectangle(corner_radius=0.2, width=11, height=5.6, fill_color="#1e293b", fill_opacity=1, stroke_color=GRIS).shift(UP * 0.5)
        cab = T("📓  mi_cuaderno.ipynb", 24, color=GRIS).next_to(hoja.get_top(), DOWN, buff=0.2).align_to(hoja, LEFT).shift(RIGHT * 0.4)
        txt = T("Mi primera práctica (esto es una celda de texto)", 24, color="#e2e8f0").next_to(cab, DOWN, buff=0.35, aligned_edge=LEFT)
        c1 = codigo(["edad = 30", "print(edad + 1)"], 24).next_to(txt, DOWN, buff=0.35, aligned_edge=LEFT).shift(RIGHT * 1.1)
        prompt1 = C("[ ]:", 22, GRIS).next_to(c1, LEFT, buff=0.25)
        play_b = Triangle(color=VERDE, fill_color=VERDE, fill_opacity=1).rotate(-PI / 2).scale(0.18).next_to(prompt1, LEFT, buff=0.2)
        with self.voz("Un cuaderno es como una libreta dividida en trocitos, que se llaman celdas. Hay celdas de texto, para explicar, y celdas de código, para programar."):
            self.play(FadeIn(hoja), FadeIn(cab))
            self.play(FadeIn(txt, shift=DOWN * 0.2))
            self.play(FadeIn(c1, shift=DOWN * 0.2), FadeIn(prompt1), FadeIn(play_b))
        out1 = salida(["31"]).next_to(c1, DOWN, buff=0.45, aligned_edge=LEFT)
        with self.voz("Escribes el código en una celda y pulsas el botón de play, o Mayúsculas más Intro. Python ejecuta esa celda y el resultado aparece justo debajo."):
            self.play(Indicate(play_b, scale_factor=1.6, color=VERDE))
            self.play(Transform(prompt1, C("[1]:", 22, AMARILLO).move_to(prompt1)), FadeIn(out1, shift=DOWN * 0.2))
        with self.voz("Ese numerito entre corchetes te dice en qué orden se han ejecutado las celdas. Importante: si cierras el cuaderno, se olvida de todo, y hay que volver a ejecutar las celdas desde arriba."):
            self.play(Indicate(prompt1, color=AMARILLO, scale_factor=1.5))
        self.limpiar()
        f1 = self.ficha("Celda", "Un trocito del cuaderno. Se ejecuta por separado y su resultado sale debajo.", "📓", AZUL).shift(UP * 1.6)
        f2 = self.ficha("Google Colab", "Un cuaderno de Jupyter en el navegador. Gratis, sin instalar nada, y con tarjeta gráfica prestada.", "☁️", AMARILLO).shift(DOWN * 1.4)
        with self.voz("Celda: cada trocito del cuaderno, que se ejecuta por separado."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y Google Colab: es un cuaderno de Jupyter que funciona en el navegador. No instalas nada, es gratis, y Google te presta un ordenador potente para entrenar modelos."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 3. PRINT Y VARIABLES ----------------
        s = self.seccion(3, "print y variables")
        c = codigo(['print("Hola, Pau")'], 34).shift(UP * 1.2)
        with self.voz("La primera instrucción que aprende todo el mundo es print. Print significa imprimir, y sirve para escribir algo en la pantalla."):
            self.play(FadeIn(c))
        o = salida(["Hola, Pau"], 34).shift(DOWN * 0.8)
        with self.voz("Entre paréntesis pones lo que quieres mostrar. Y si es texto, va entre comillas. Ejecutas, y aparece: Hola, Pau."):
            self.play(Indicate(c[1][0][5:], color=AMARILLO))
            self.play(TransformFromCopy(c[1][0][7:15], o[1][0]), FadeIn(o[0]), FadeIn(o[2]))
        self.limpiar()

        self.decir("Ahora, la idea más importante de la programación: la variable.")
        cv = codigo(["edad = 30"], 34).shift(LEFT * 3.5 + UP * 1)
        caja = caja_var("edad", "30").shift(RIGHT * 3 + UP * 0.6)
        memo = T("memoria del ordenador", 22, color=GRIS).next_to(caja, DOWN, buff=0.5)
        with self.voz("Una variable es una caja con una etiqueta. En la etiqueta pone el nombre, edad, y dentro guardas un valor, treinta."):
            self.play(FadeIn(cv))
            self.play(DrawBorderThenFill(caja[0]), FadeIn(caja[1], shift=DOWN * 0.2), FadeIn(memo))
            self.play(TransformFromCopy(cv[1][0][-2:], caja[2]), run_time=1.2)
        igual = T("=  significa «guarda en», no «es igual a»", 28, color=AMARILLO).shift(DOWN * 1.7)
        with self.voz("Fíjate en el símbolo igual. En programación no significa «es igual». Significa: guarda lo de la derecha en la caja de la izquierda."):
            self.play(Indicate(cv[1][0][4], scale_factor=2), Write(igual))
        cv2 = codigo(["edad = 30", "edad = 31"], 34).move_to(cv).align_to(cv, UP)
        with self.voz("Si después escribes edad igual a treinta y uno, la caja no se duplica: se saca el treinta y se mete el treinta y uno. Una caja solo guarda una cosa a la vez."):
            self.play(Transform(cv, cv2))
            cambia_valor(self, caja, "31")
        cv3 = codigo(["edad = 30", "edad = 31", "edad = edad + 1"], 34).move_to(cv2).align_to(cv2, UP)
        with self.voz("Y esto es muy típico: edad igual a edad más uno. Python primero calcula la derecha: lo que hay en la caja, treinta y uno, más uno, treinta y dos. Y luego lo guarda en la caja."):
            self.play(Transform(cv, cv3), FadeOut(igual))
            calc = T("31 + 1 = 32", 32, color=AMARILLO).next_to(memo, DOWN, buff=0.3)
            self.play(Write(calc))
            cambia_valor(self, caja, "32")
        self.limpiar()
        cajas = VGroup(caja_var("nombre", '"Pau"', VERDE), caja_var("altura", "1.80", NARANJA), caja_var("aprobado", "True", MORADO)).arrange(RIGHT, buff=0.9).shift(UP * 0.8)
        with self.voz("Puedes tener todas las cajas que quieras, cada una con su nombre: nombre, altura, aprobado. Cada una guarda una cosa distinta."):
            self.play(LaggedStart(*[FadeIn(cj, shift=DOWN * 0.5) for cj in cajas], lag_ratio=0.4), run_time=2)
        reglas = VGroup(
            VGroup(E("✅", 34), C("mi_edad", 26, VERDE), T("con guion bajo", 24, color=GRIS)).arrange(RIGHT, buff=0.3),
            VGroup(E("❌", 34), C("mi edad", 26, ROJO), T("no puede tener espacios", 24, color=GRIS)).arrange(RIGHT, buff=0.3),
            VGroup(E("❌", 34), C("2edad", 26, ROJO), T("no puede empezar por número", 24, color=GRIS)).arrange(RIGHT, buff=0.3),
            VGroup(E("⚠️", 34), C("Edad ≠ edad", 26, AMARILLO), T("mayúsculas cuentan", 24, color=GRIS)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).shift(DOWN * 1.35)
        with self.voz("Reglas para los nombres: sin espacios, usa guion bajo. No pueden empezar por número. Y las mayúsculas cuentan: Edad con mayúscula y edad en minúscula son dos cajas distintas."):
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in reglas], lag_ratio=0.5), run_time=3)
        self.limpiar()
        f1 = self.ficha("Variable", "Una caja con etiqueta donde el programa guarda un dato para usarlo después.", "📦", AZUL).shift(UP * 1.6)
        f2 = self.ficha("Comentario  ( # )", "Texto que empieza por # y que Python ignora. Son notas para las personas.", "📝", GRIS).shift(DOWN * 1.4)
        with self.voz("Ficha: variable, una caja con etiqueta donde guardas un dato para usarlo después."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y otra cosa que verás mucho: el comentario. Todo lo que va después de una almohadilla, Python se lo salta. Son notas para que las personas entiendan el código."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 4. TIPOS Y OPERACIONES ----------------
        s = self.seccion(4, "Tipos de datos y operaciones")
        self.decir("No todo lo que guardas en una caja es igual. Python distingue varios tipos de datos. Los cuatro básicos son estos.")
        tipos = VGroup(
            VGroup(caja_var("int", "30", AZUL), T("número entero", 24), T("edad, goles", 22, color=GRIS)).arrange(DOWN, buff=0.2),
            VGroup(caja_var("float", "1.80", NARANJA), T("número con decimales", 24), T("altura, precio", 22, color=GRIS)).arrange(DOWN, buff=0.2),
            VGroup(caja_var("str", '"Pau"', VERDE), T("texto (entre comillas)", 24), T("nombre, ciudad", 22, color=GRIS)).arrange(DOWN, buff=0.2),
            VGroup(caja_var("bool", "True", MORADO), T("sí o no", 24), T("True / False", 22, color=GRIS)).arrange(DOWN, buff=0.2),
        ).arrange(RIGHT, buff=0.55).shift(UP * 0.4)
        texts = [
            "Int, de integer: números enteros, sin coma. Una edad, un número de goles.",
            "Float: números con decimales. Ojo, en programación el decimal se escribe con punto, no con coma. Uno punto ochenta.",
            "Str, de string, que significa cadena: es texto. Siempre va entre comillas, para que Python sepa que es texto y no el nombre de una caja.",
            "Y bool, de booleano: solo puede valer True o False, verdadero o falso. Como un interruptor: encendido o apagado.",
        ]
        for tp, tx in zip(tipos, texts):
            with self.voz(tx):
                self.play(FadeIn(tp, shift=UP * 0.3))
        ty = codigo(['type(1.80)   # → float'], 26).shift(DOWN * 2)
        with self.voz("Si no sabes de qué tipo es algo, se lo preguntas a Python con type, que significa tipo."):
            self.play(FadeIn(ty))
        self.limpiar()

        f1 = self.ficha("Tipo de dato", "La clase de cosa que hay en la caja: número entero, decimal, texto o sí/no.", "🏷️", AZUL).shift(UP * 1.6)
        f2 = self.ficha("String (str)", "Texto. Siempre entre comillas: \"hola\". Es una cadena de letras.", "🔤", VERDE).shift(DOWN * 1.4)
        with self.voz("Ficha: tipo de dato, la clase de cosa que hay dentro de la caja."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y string: texto, siempre entre comillas. Se llama cadena porque es una cadena de letras, una detrás de otra."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        self.decir("Con los números puedes hacer cuentas, como con una calculadora. Vamos a hacerlas.")
        ops = [("7 + 2", "9", "sumar"), ("7 - 2", "5", "restar"), ("7 * 2", "14", "multiplicar"), ("7 / 2", "3.5", "dividir"),
               ("7 // 2", "3", "dividir sin decimales"), ("7 % 2", "1", "el resto de la división"), ("7 ** 2", "49", "potencia (7 al cuadrado)")]
        filas = VGroup()
        for a, b, c_ in ops:
            filas.add(VGroup(C(a, 30, WHITE), C("→", 30, GRIS), C(b, 30, AMARILLO), T(c_, 24, color=GRIS)))
        for f in filas:
            f[1].next_to(f[0], RIGHT, buff=0.3)
        filas.arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(LEFT * 1.5 + UP * 0.5)
        for f in filas:
            f[1].move_to([0.3, f[1].get_y(), 0]).shift(LEFT * 1.5)
            f[2].next_to(f[1], RIGHT, buff=0.3)
            f[3].move_to([3.2, f[2].get_y(), 0], aligned_edge=LEFT)
        with self.voz("Más, menos, y el asterisco para multiplicar. La barra para dividir: siete entre dos, tres coma cinco."):
            for f in filas[:4]:
                self.play(FadeIn(f[0]), run_time=0.3)
                self.play(FadeIn(f[1]), FadeIn(f[2], shift=LEFT * 0.3), FadeIn(f[3]), run_time=0.5)
        with self.voz("Doble barra: divide y tira los decimales, da tres. El porcentaje no es porcentaje: es el resto de la división. Siete entre dos da tres y sobra uno. Y doble asterisco es la potencia: siete al cuadrado, cuarenta y nueve."):
            for f in filas[4:]:
                self.play(FadeIn(f[0]), run_time=0.3)
                self.play(FadeIn(f[1]), FadeIn(f[2], shift=LEFT * 0.3), FadeIn(f[3]), run_time=0.5)
        self.limpiar()
        izq = VGroup(C("3 + 3", 40), C("6", 48, AMARILLO)).arrange(DOWN, buff=0.5).shift(LEFT * 3.5 + UP * 0.6)
        der = VGroup(C('"3" + "3"', 40), C('"33"', 48, VERDE)).arrange(DOWN, buff=0.5).shift(RIGHT * 3 + UP * 0.6)
        ti = T("números", 26, color=AZUL).next_to(izq, UP, buff=0.4)
        td = T("textos", 26, color=VERDE).next_to(der, UP, buff=0.4)
        with self.voz("Ahora, una trampa muy típica. Tres más tres son seis. Pero si son textos, entre comillas, el más los pega uno detrás de otro: tres más tres da treinta y tres. Para Python, el texto tres no es un número: es un dibujito."):
            self.play(FadeIn(izq[0]), FadeIn(ti), FadeIn(der[0]), FadeIn(td))
            self.play(TransformFromCopy(izq[0], izq[1]))
            self.play(TransformFromCopy(der[0], der[1]))
        conv = codigo(['int("3") + 3      # → 6', 'str(3) + "3"      # → "33"', 'f"Tengo {edad} años"'], 26).shift(DOWN * 1.6)
        with self.voz("Para cambiar de tipo usas int, float o str como si fueran conversores. Y para meter una variable dentro de un texto, se usa una f delante de las comillas y la variable entre llaves. Se llama f-string."):
            self.play(FadeIn(conv, shift=UP * 0.3))
        self.limpiar()
        comp = VGroup(*[VGroup(C(a, 32), C("→", 32, GRIS), C(b, 32, VERDE if b == "True" else ROJO)).arrange(RIGHT, buff=0.35) for a, b in
                        [("5 > 3", "True"), ("5 < 3", "False"), ("5 == 5", "True"), ("5 != 5", "False"), ("edad >= 18", "True")]]
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).shift(LEFT * 2 + UP * 0.4)
        nota = VGroup(T("==  compara", 28, color=AMARILLO), T("=  guarda", 28, color=AZUL), T("!=  distinto", 28, color=GRIS)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(RIGHT * 3.8 + UP * 0.4)
        with self.voz("Y también puedes comparar. ¿Cinco es mayor que tres? Python responde con un booleano: True, verdadero. Estas preguntas son las que luego usaremos para tomar decisiones."):
            self.play(LaggedStart(*[FadeIn(cm, shift=RIGHT * 0.2) for cm in comp], lag_ratio=0.4), run_time=3)
        with self.voz("Cuidado: para preguntar si dos cosas son iguales se usan dos iguales seguidos. Uno solo es guardar. Y exclamación igual significa distinto."):
            self.play(FadeIn(nota, shift=LEFT * 0.3))
        self.limpiar()

        # ---------------- 5. LISTAS Y DICCIONARIOS ----------------
        s = self.seccion(5, "Listas y diccionarios")
        self.decir("Una caja guarda una sola cosa. ¿Y si quiero guardar muchas? Por ejemplo, todas las frutas de la compra. Para eso está la lista.")
        cl = codigo(['frutas = ["pera", "kiwi", "uva"]'], 28).shift(UP * 2.2)
        vag = VGroup()
        for i, fr in enumerate(["pera", "kiwi", "uva"]):
            r = RoundedRectangle(corner_radius=0.12, width=2, height=1.1, color=AZUL, fill_color="#1e293b", fill_opacity=1, stroke_width=4)
            vag.add(VGroup(r, C(f'"{fr}"', 26, WHITE).move_to(r), T(str(i), 26, color=AMARILLO, weight=BOLD).next_to(r, DOWN, buff=0.15)))
        vag.arrange(RIGHT, buff=0.25).shift(DOWN * 0.1)
        loco = E("🚂", 90).next_to(vag, LEFT, buff=0.2)
        with self.voz("Una lista es como un tren. Cada vagón lleva una cosa. Se escribe entre corchetes, con las cosas separadas por comas."):
            self.play(FadeIn(cl))
            self.play(FadeIn(loco, shift=RIGHT), LaggedStart(*[FadeIn(VGroup(v[0], v[1]), shift=RIGHT) for v in vag], lag_ratio=0.3), run_time=2)
        with self.voz("Cada vagón tiene un número de posición, que se llama índice. Y aquí viene lo raro: en Python se empieza a contar desde cero. El primer vagón es el cero, no el uno."):
            self.play(LaggedStart(*[FadeIn(v[2], scale=2) for v in vag], lag_ratio=0.4))
            self.play(Indicate(vag[0][2], scale_factor=2))
        acc = codigo(['frutas[0]    # → "pera"', 'frutas[-1]   # → "uva"  (el último)', 'len(frutas)  # → 3'], 26).shift(DOWN * 1.75)
        with self.voz("Para sacar un vagón pones el nombre y el índice entre corchetes. Frutas cero es pera. Menos uno es un truco para coger el último. Y len, de length, longitud, te dice cuántos hay."):
            self.play(FadeIn(acc))
            self.play(Indicate(vag[0], color=AMARILLO), Indicate(acc[1][0], color=AMARILLO))
            self.play(Indicate(vag[2], color=AMARILLO), Indicate(acc[1][1], color=AMARILLO))
        nuevo = VGroup(RoundedRectangle(corner_radius=0.12, width=2, height=1.1, color=VERDE, fill_color="#1e293b", fill_opacity=1, stroke_width=4))
        nuevo.add(C('"melón"', 26, WHITE).move_to(nuevo[0]), T("3", 26, color=AMARILLO, weight=BOLD).next_to(nuevo[0], DOWN, buff=0.15))
        nuevo.next_to(vag, RIGHT, buff=0.25)
        cl2 = codigo(['frutas.append("melón")'], 28).move_to(cl)
        with self.voz("Y con append, que significa añadir, enganchas un vagón nuevo al final. Las listas pueden crecer y cambiar."):
            self.play(FadeOut(acc), Transform(cl, cl2))
            grupo = VGroup(loco, vag)
            self.play(grupo.animate.shift(LEFT * 1.1))
            nuevo.next_to(vag, RIGHT, buff=0.25)
            self.play(FadeIn(nuevo, shift=LEFT * 2))
        self.limpiar()

        cd = codigo(['persona = {"nombre": "Pau",', '           "edad": 30,', '           "ciudad": "Barcelona"}'], 26).shift(UP * 1.8)
        with self.voz("La segunda estructura es el diccionario. En una lista buscas por posición. En un diccionario buscas por nombre, como en una agenda de contactos."):
            self.play(FadeIn(cd))
        filas = VGroup()
        for k, v in [("nombre", '"Pau"'), ("edad", "30"), ("ciudad", '"Barcelona"')]:
            kk = VGroup(RoundedRectangle(corner_radius=0.1, width=2.4, height=0.75, fill_color=MORADO, fill_opacity=0.85, stroke_width=0), C(k, 26, WHITE))
            kk[1].move_to(kk[0])
            vv = VGroup(RoundedRectangle(corner_radius=0.1, width=3.2, height=0.75, color=GRIS, fill_color="#1e293b", fill_opacity=1), C(v, 26, WHITE))
            vv[1].move_to(vv[0])
            filas.add(VGroup(E("🔑", 40), kk, Arrow(LEFT * 0.5, RIGHT * 0.5, color=GRIS, buff=0), vv).arrange(RIGHT, buff=0.25))
        filas.arrange(DOWN, buff=0.2).shift(DOWN * 0.5 + LEFT * 2.2)
        with self.voz("Se escribe entre llaves. Cada elemento es una pareja: una clave, que es como la llave o el nombre, y un valor, lo que guarda. Nombre, Pau. Edad, treinta. Ciudad, Barcelona."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in filas], lag_ratio=0.5), run_time=2.5)
        q = codigo(['persona["edad"]', '# → 30'], 26).shift(RIGHT * 4.2 + DOWN * 0.5)
        with self.voz("Para sacar un valor, pones el nombre de la clave entre corchetes. Persona, edad: treinta. Como buscar a alguien en la agenda por su nombre."):
            self.play(FadeIn(q))
            self.play(Indicate(filas[1], color=AMARILLO))
        self.limpiar()
        f1 = self.ficha("Lista  [ ]", "Varias cosas en fila, en orden. Se buscan por posición (índice), empezando en 0.", "🚃", AZUL).shift(UP * 1.6)
        f2 = self.ficha("Diccionario  { }", "Parejas clave → valor. Se busca por el nombre de la clave, como en una agenda.", "📒", MORADO).shift(DOWN * 1.4)
        with self.voz("Resumiendo con dos fichas. Lista, con corchetes: cosas en fila, que se buscan por posición, empezando en cero."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Diccionario, con llaves: parejas de clave y valor, que se buscan por nombre. Hay otros dos que verás en los apuntes: la tupla, que es una lista que no se puede cambiar, y el set, un conjunto sin repetidos."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 6. IF ----------------
        s = self.seccion(6, "Decidir: if, elif, else")
        sem = E("🚦", 110).shift(LEFT * 4.5 + UP * 0.5)
        reglas = VGroup(T("SI está verde → pasa", 30, color=VERDE), T("SI NO, SI está ámbar → frena", 30, color=AMARILLO),
                        T("SI NO → para", 30, color=ROJO)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(RIGHT * 1.2 + UP * 0.5)
        with self.voz("Hasta ahora el programa hacía todo seguido. Pero muchas veces hay que decidir. Como en un semáforo: si está verde, pasas. Si no, si está ámbar, frenas. Y si no, paras."):
            self.play(FadeIn(sem))
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in reglas], lag_ratio=0.6), run_time=3)
        with self.voz("En Python, si se dice if, si no si se dice elif, y si no se dice else."):
            self.play(Transform(reglas[0], T("if   verde → pasa", 30, color=VERDE).move_to(reglas[0], aligned_edge=LEFT)))
            self.play(Transform(reglas[1], T("elif ámbar → frena", 30, color=AMARILLO).move_to(reglas[1], aligned_edge=LEFT)))
            self.play(Transform(reglas[2], T("else → para", 30, color=ROJO).move_to(reglas[2], aligned_edge=LEFT)))
        self.limpiar()
        ci = codigo(["nota = 7", "if nota >= 9:", '    print("Sobresaliente")', "elif nota >= 5:", '    print("Aprobado")', "else:", '    print("Suspenso")'], 28).shift(LEFT * 2.6 + UP * 0.4)
        fl = ci[1]
        with self.voz("Vamos con un ejemplo de verdad: poner la nota. Tenemos nota igual a siete."):
            self.play(FadeIn(ci))
        flecha = Arrow(LEFT, RIGHT, color=AMARILLO, stroke_width=6).scale(0.45).next_to(fl[1], LEFT, buff=0.35)
        p1 = VGroup(C("7 >= 9 ?", 30), C("False", 30, ROJO)).arrange(RIGHT, buff=0.4).shift(RIGHT * 3.6 + UP * 1.5)
        with self.voz("Python llega al if y hace la pregunta: ¿siete es mayor o igual que nueve? No. Es False. Así que se salta lo que hay dentro."):
            self.play(FadeIn(flecha))
            self.play(Write(p1[0]))
            self.play(FadeIn(p1[1], scale=1.5), fl[2].animate.set_opacity(0.3))
        p2 = VGroup(C("7 >= 5 ?", 30), C("True", 30, VERDE)).arrange(RIGHT, buff=0.4).next_to(p1, DOWN, buff=0.5, aligned_edge=LEFT)
        o = salida(["Aprobado"], 30).next_to(p2, DOWN, buff=0.7, aligned_edge=LEFT)
        with self.voz("Baja al elif: ¿siete es mayor o igual que cinco? Sí, True. Entonces ejecuta lo de dentro y escribe: Aprobado."):
            self.play(flecha.animate.next_to(fl[3], LEFT, buff=0.35))
            self.play(Write(p2[0]))
            self.play(FadeIn(p2[1], scale=1.5))
            self.play(flecha.animate.next_to(fl[4], LEFT, buff=0.35), Indicate(fl[4], color=VERDE))
            self.play(FadeIn(o, shift=DOWN * 0.2))
        with self.voz("Y como ya ha encontrado una que se cumple, el else ni lo mira. El else es el plan B: solo se usa si no se ha cumplido nada de lo anterior."):
            self.play(fl[5].animate.set_opacity(0.3), fl[6].animate.set_opacity(0.3))
        dosp = VGroup(marca(fl[1][-1]), marca(fl[3][-1]), marca(fl[5][-1]))
        sang = VGroup(marca(fl[2], AZUL), marca(fl[4], AZUL), marca(fl[6], AZUL))
        with self.voz("Dos detalles que causan muchos errores. Uno: al final de la pregunta siempre van dos puntos."):
            self.play(fl.animate.set_opacity(1), Create(dosp))
        with self.voz("Y dos: lo que va dentro del if se escribe un poco hacia la derecha, con cuatro espacios. Eso se llama sangría, o indentación, y es como Python sabe qué está dentro y qué está fuera."):
            self.play(FadeOut(dosp), Create(sang))
        self.limpiar()
        f1 = self.ficha("Condición", "Una pregunta de sí o no (True/False). Por ejemplo: ¿nota >= 5?", "❓", AMARILLO).shift(UP * 1.6)
        f2 = self.ficha("Sangría (indentación)", "Los 4 espacios a la izquierda. Marcan qué líneas van DENTRO del if, del for o de la función.", "↪️", AZUL).shift(DOWN * 1.4)
        with self.voz("Fichas. Condición: una pregunta de sí o no, que da True o False."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Sangría o indentación: los cuatro espacios de la izquierda. En Python no son decoración: marcan qué va dentro de qué. Si los pones mal, error."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 7. BUCLES ----------------
        s = self.seccion(7, "Repetir: bucles for y while")
        self.decir("Los ordenadores son geniales para una cosa: repetir sin cansarse. Para repetir se usan los bucles. Hay dos: for y while.")
        cf = codigo(["frutas = [\"pera\", \"kiwi\", \"uva\"]", "for fruta in frutas:", "    print(\"Me como una\", fruta)"], 26).shift(UP * 2)
        vag = VGroup()
        for fr in ["pera", "kiwi", "uva"]:
            r = RoundedRectangle(corner_radius=0.12, width=1.8, height=0.9, color=AZUL, fill_color="#1e293b", fill_opacity=1, stroke_width=4)
            vag.add(VGroup(r, C(f'"{fr}"', 24, WHITE).move_to(r)))
        vag.arrange(RIGHT, buff=0.2).shift(LEFT * 3 + DOWN * 0.6)
        cajaf = caja_var("fruta", '""', NARANJA).shift(RIGHT * 1.6 + DOWN * 0.6)
        with self.voz("For significa «para cada». Esta línea se lee así: para cada fruta en la lista frutas, haz lo de dentro. Es como repartir: para cada amigo de la fiesta, dale un caramelo."):
            self.play(FadeIn(cf))
            self.play(FadeIn(vag), FadeIn(cajaf))
        outs = VGroup(*[C(f"Me como una {x}", 22, VERDE) for x in ["pera", "kiwi", "uva"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(RIGHT * 4.6 + DOWN * 0.6)
        puntero = Arrow(UP, DOWN, color=AMARILLO, stroke_width=6).scale(0.4).next_to(vag[0], UP, buff=0.1)
        with self.voz("En cada vuelta, Python coge el siguiente vagón, lo mete en la caja fruta y ejecuta lo de dentro. Primera vuelta, pera. Segunda, kiwi. Tercera, uva. Y cuando se acaba la lista, el bucle termina solo."):
            self.play(FadeIn(puntero))
            for i, fr in enumerate(["pera", "kiwi", "uva"]):
                if i:
                    self.play(puntero.animate.next_to(vag[i], UP, buff=0.1), run_time=0.5)
                cambia_valor(self, cajaf, f'"{fr}"', 0.6)
                self.play(FadeIn(outs[i], shift=LEFT * 0.2), run_time=0.5)
        fi = self.ficha("Bucle  e  iteración", "Bucle: un trozo de código que se repite. Cada vuelta del bucle se llama iteración.", "🔁", NARANJA).scale(0.75).to_edge(DOWN, buff=1.05)
        with self.voz("Esto se llama bucle: código que se repite. Y cada vuelta se llama iteración."):
            self.play(FadeIn(fi, shift=UP))
        self.limpiar()

        cs = codigo(["total = 0", "for n in [3, 5, 2]:", "    total = total + n", "print(total)"], 28).shift(LEFT * 3 + UP * 0.6)
        ct = caja_var("total", "0", VERDE).shift(RIGHT * 2.5 + UP * 1)
        with self.voz("Un uso súper típico: sumar. Empezamos con una caja total que vale cero. Y para cada número de la lista, lo vamos añadiendo."):
            self.play(FadeIn(cs), FadeIn(ct))
        cuentas = ["0 + 3 = 3", "3 + 5 = 8", "8 + 2 = 10"]
        res = ["3", "8", "10"]
        txt = C("", 28)
        with self.voz("Vuelta uno: cero más tres, tres. Vuelta dos: tres más cinco, ocho. Vuelta tres: ocho más dos, diez. Al final, print escribe diez."):
            for cu, rs in zip(cuentas, res):
                nt = C(cu, 30, AMARILLO).next_to(ct, DOWN, buff=0.5)
                self.play(FadeTransform(txt, nt), run_time=0.5)
                txt = nt
                cambia_valor(self, ct, rs, 0.6)
            o = salida(["10"], 28).next_to(txt, DOWN, buff=0.5)
            self.play(FadeIn(o))
        self.limpiar()
        rg = codigo(["for i in range(5):", "    print(i)"], 28).shift(LEFT * 3 + UP * 1)
        o = salida(["0", "1", "2", "3", "4"], 24).next_to(rg, RIGHT, buff=1.2).align_to(rg, UP)
        with self.voz("Y si quieres repetir algo un número de veces, se usa range, que significa rango. Range de cinco da los números del cero al cuatro: cinco números, empezando otra vez en cero."):
            self.play(FadeIn(rg))
            self.play(LaggedStart(*[FadeIn(x, shift=DOWN * 0.2) for x in o[1]], lag_ratio=0.3), FadeIn(o[0]), FadeIn(o[2]), run_time=2)
        comp = codigo(["dobles = [x * 2 for x in [1, 2, 3]]", "# → [2, 4, 6]"], 26).shift(DOWN * 1.6)
        with self.voz("En los apuntes verás también esta forma corta, que se llama comprensión de listas: crea una lista nueva haciendo algo con cada elemento. Aquí, el doble de cada número."):
            self.play(FadeIn(comp, shift=UP * 0.3))
        self.limpiar()

        cw = codigo(["hambre = 3", "while hambre > 0:", '    print("Ñam")', "    hambre = hambre - 1"], 28).shift(LEFT * 3 + UP * 0.6)
        ch = caja_var("hambre", "3", ROJO).shift(RIGHT * 2.5 + UP * 1.1)
        with self.voz("El otro bucle es while, que significa «mientras». Repite mientras una condición sea verdad. Mientras tengas hambre, come."):
            self.play(FadeIn(cw), FadeIn(ch))
        burg = VGroup()
        with self.voz("Hambre vale tres: como, y baja a dos. Como, y baja a uno. Como, y baja a cero. Ahora la pregunta, ¿hambre mayor que cero?, es False, y el bucle para."):
            for v in ["2", "1", "0"]:
                b = E("🍔", 45)
                burg.add(b)
                burg.arrange(RIGHT, buff=0.2).next_to(ch, DOWN, buff=0.5)
                self.play(FadeIn(b, scale=0.5), run_time=0.4)
                cambia_valor(self, ch, v, 0.5)
            self.play(Indicate(cw[1][1], color=ROJO))
        aviso = VGroup(E("⚠️", 50), T("Si la condición nunca se vuelve False → bucle infinito", 26, color=ROJO)).arrange(RIGHT, buff=0.3).shift(DOWN * 1.9)
        with self.voz("Peligro: si se te olvida la última línea, la que resta uno, el hambre nunca baja y el bucle no para jamás. Se llama bucle infinito. En Colab se para con el botón de stop."):
            self.play(cw[1][3].animate.set_opacity(0.2), FadeIn(aviso, shift=UP * 0.3))
        self.limpiar()

        # ---------------- 8. FUNCIONES ----------------
        s = self.seccion(8, "Funciones")
        maq = RoundedRectangle(corner_radius=0.3, width=3, height=2.2, fill_color=MORADO, fill_opacity=0.3, stroke_color=MORADO, stroke_width=5).shift(UP * 0.5)
        mt = T("exprimidor", 28, color=WHITE).move_to(maq)
        ent = E("🍊", 70).shift(LEFT * 5 + UP * 0.5)
        sal = E("🧃", 70).shift(RIGHT * 4.6 + UP * 0.5)
        a1 = Arrow(LEFT * 3.8 + UP * 0.5, maq.get_left(), color=GRIS, buff=0.1)
        a2 = Arrow(maq.get_right(), RIGHT * 3.6 + UP * 0.5, color=GRIS, buff=0.1)
        with self.voz("Una función es como una máquina. Un exprimidor: le metes una naranja por un lado, hace su trabajo dentro, y por el otro lado sale un zumo."):
            self.play(FadeIn(maq), Write(mt), GrowArrow(a1), GrowArrow(a2))
            self.play(FadeIn(ent))
            self.play(ent.animate.move_to(maq).scale(0.3).set_opacity(0), run_time=1)
            self.play(Wiggle(maq), Wiggle(mt))
            self.play(FadeIn(sal, shift=RIGHT))
        with self.voz("La ventaja: la construyes una vez y la usas todas las veces que quieras, sin tener que volver a explicar cómo se exprime."):
            for _ in range(2):
                n = E("🍊", 50).shift(LEFT * 5 + UP * 0.5)
                self.play(FadeIn(n), run_time=0.3)
                self.play(n.animate.move_to(maq).scale(0.3).set_opacity(0), Indicate(sal), run_time=0.7)
        self.limpiar()
        cf = codigo(["def doble(numero):", "    resultado = numero * 2", "    return resultado", "", "doble(4)     # → 8", "doble(10)    # → 20"], 28).shift(LEFT * 2.6 + UP * 0.5)
        fl = cf[1]
        with self.voz("Así se crea una función en Python. Def, de define, definir. Luego el nombre de la máquina, doble. Y entre paréntesis, lo que entra."):
            self.play(FadeIn(cf))
            m = marca(fl[0])
            self.play(Create(m))
        maq2 = VGroup(RoundedRectangle(corner_radius=0.2, width=2.2, height=1.4, fill_color=MORADO, fill_opacity=0.3, stroke_color=MORADO, stroke_width=4), T("doble", 28))
        maq2[1].move_to(maq2[0])
        maq2.shift(RIGHT * 3.8 + UP * 1.2)
        with self.voz("Lo que entra se llama parámetro. Aquí, numero. Es una caja que se rellena cada vez que usas la función."):
            self.play(Transform(m, marca(fl[0][9:15])), FadeIn(maq2))
        with self.voz("Dentro, con sangría, va el trabajo: multiplicar por dos. Y return, que significa devolver, es lo que sale por el otro lado. El zumo."):
            self.play(Transform(m, marca(VGroup(fl[1], fl[2]))))
            self.play(Indicate(fl[2][:6], color=AMARILLO))
        cuatro = C("4", 40, AZUL).next_to(maq2, LEFT, buff=1.2)
        ocho = C("8", 40, VERDE).next_to(maq2, RIGHT, buff=0.3)
        with self.voz("Y para usarla, la llamas por su nombre: doble de cuatro. El cuatro entra, se multiplica por dos, y sale un ocho. Doble de diez, sale veinte."):
            self.play(Transform(m, marca(fl[4])), FadeIn(cuatro))
            self.play(cuatro.animate.move_to(maq2).set_opacity(0), Wiggle(maq2), run_time=1)
            self.play(FadeIn(ocho, shift=RIGHT * 0.4))
            self.play(Transform(m, marca(fl[5])), Transform(ocho, C("20", 40, VERDE).next_to(maq2, RIGHT, buff=0.3)))
        self.limpiar()
        dif = VGroup(
            VGroup(C("print", 34, AZUL), T("lo enseña en pantalla", 26), T("(como decirlo en voz alta)", 22, color=GRIS)).arrange(DOWN, buff=0.2),
            VGroup(C("return", 34, VERDE), T("lo devuelve para usarlo", 26), T("(como darte el zumo en la mano)", 22, color=GRIS)).arrange(DOWN, buff=0.2),
        ).arrange(RIGHT, buff=1.5).shift(UP * 1.2)
        with self.voz("Una duda muy típica: ¿qué diferencia hay entre print y return? Print solo enseña algo en pantalla, como decirlo en voz alta. Return te lo da en la mano, para que lo guardes en una caja y sigas usándolo."):
            self.play(FadeIn(dif[0], shift=UP * 0.2))
            self.play(FadeIn(dif[1], shift=UP * 0.2))
        ya = codigo(["len([1, 2, 3])   # → 3", "sum([1, 2, 3])   # → 6", "max([1, 9, 3])   # → 9"], 26).shift(DOWN * 1.4)
        with self.voz("Por cierto, ya has usado funciones sin saberlo: print, len, type. Python trae muchas de serie, como sum para sumar o max para el más grande."):
            self.play(FadeIn(ya, shift=UP * 0.3))
        self.limpiar()
        f1 = self.ficha("Función  (def)", "Una máquina con nombre: recibe algo, hace un trabajo y devuelve un resultado. Se escribe una vez y se usa muchas.", "🧃", MORADO).shift(UP * 1.6)
        f2 = self.ficha("Parámetro  y  return", "Parámetro: lo que entra en la máquina. return: lo que sale de ella.", "↔️", VERDE).shift(DOWN * 1.4)
        with self.voz("Fichas. Función: una máquina con nombre que recibe algo, trabaja y devuelve un resultado. En la práctica de automatización os piden dividir el programa en funciones, así que esto es clave."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Parámetro: lo que entra. Return: lo que sale."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 9. LIBRERÍAS ----------------
        s = self.seccion(9, "import y las librerías de IA")
        caja_h = E("🧰", 120).shift(LEFT * 4 + UP * 0.4)
        ci = codigo(["import numpy as np", "import pandas as pd"], 30).shift(RIGHT * 1.8 + UP * 0.9)
        with self.voz("Python, recién instalado, sabe hacer cosas básicas. Pero puedes traerle cajas de herramientas que ha hecho otra gente. Eso es una librería. Y para traerla se usa import, que significa importar."):
            self.play(FadeIn(caja_h, scale=0.6))
            self.play(FadeIn(ci))
        apodo = T("as np  =  «llámala np, que es más corto»", 28, color=AMARILLO).next_to(ci, DOWN, buff=0.5)
        with self.voz("Lo de as np es un apodo: en vez de escribir numpy cada vez, escribes np. Todo el mundo usa los mismos apodos: np para NumPy y pd para pandas."):
            self.play(Indicate(ci[1][0][-4:], scale_factor=1.4), Write(apodo))
        pip = codigo(["!pip install nombre_libreria"], 24).next_to(apodo, DOWN, buff=0.5)
        with self.voz("Si una librería no está instalada, se instala con pip install. Pero en Colab, las de IA ya vienen puestas."):
            self.play(FadeIn(pip))
        self.limpiar()
        self.decir("Ahora, las seis librerías que vas a oír todo el curso. Te las presento con un dibujo cada una.")
        libs = [
            ("🧮", "NumPy", "cálculo con muchos números a la vez (arrays)", "Una calculadora gigante que hace la misma cuenta a miles de números de golpe.", AZUL),
            ("🐼", "pandas", "tablas de datos (DataFrame)", "Un Excel dentro de Python: leer, limpiar y resumir tablas.", NARANJA),
            ("📊", "Matplotlib", "gráficos", "Los lápices de colores: dibuja barras, líneas y puntos.", VERDE),
            ("🧰", "scikit-learn", "machine learning clásico", "Una caja de recetas de IA ya hechas: árboles, KNN, K-means... con fit y predict.", AMARILLO),
            ("🚗", "TensorFlow / Keras", "redes neuronales (Google)", "TensorFlow es el motor; Keras es el volante fácil para conducirlo.", MORADO),
            ("🔥", "PyTorch", "redes neuronales (Meta)", "Otro motor de redes, el favorito de los investigadores.", ROJO),
        ]
        tarjetas = VGroup()
        for em, nom, que, _, col in libs:
            card = VGroup(E(em, 60), T(nom, 28, color=col, weight=BOLD), T(que, 20, color=GRIS))
            card.arrange(DOWN, buff=0.15)
            fondo = RoundedRectangle(corner_radius=0.2, width=3.9, height=2.2, fill_color="#1e293b", fill_opacity=1, stroke_color=col)
            card.move_to(fondo)
            if card[2].width > 3.6:
                card[2].scale_to_fit_width(3.6)
            tarjetas.add(VGroup(fondo, card))
        tarjetas.arrange_in_grid(2, 3, buff=(0.3, 0.35)).shift(UP * 0.5)
        frases = [
            "NumPy: una calculadora gigante. Hace la misma cuenta a miles de números de golpe, rapidísimo. Su pieza básica se llama array, que es una lista de números con superpoderes.",
            "Pandas: es como tener Excel dentro de Python. Sirve para leer tablas, limpiarlas y resumirlas. Su tabla se llama DataFrame. Tiene un vídeo entero para ella.",
            "Matplotlib: los lápices de colores. Dibuja gráficos de barras, de líneas, de puntos.",
            "Scikit-learn: una caja de recetas de inteligencia artificial ya hechas. Árboles de decisión, vecinos cercanos, agrupar... Todas se usan igual: fit para aprender y predict para responder.",
            "TensorFlow, de Google, con Keras: para redes neuronales. TensorFlow es el motor que hace las cuentas, y Keras es el volante, la forma fácil de manejarlo.",
            "Y PyTorch, de Meta, la empresa de Facebook: otro motor de redes neuronales, muy querido en investigación. Hacen lo mismo que TensorFlow con otro estilo.",
        ]
        for tj, fr in zip(tarjetas, frases):
            with self.voz(fr):
                self.play(FadeIn(tj, scale=0.8))
        self.limpiar()
        l1 = codigo(["lista = [1, 2, 3]", "lista * 2"], 28).shift(LEFT * 3.4 + UP * 1.2)
        r1 = C("[1, 2, 3, 1, 2, 3]", 30, ROJO).next_to(l1, DOWN, buff=0.5)
        l2 = codigo(["a = np.array([1, 2, 3])", "a * 2"], 28).shift(RIGHT * 3 + UP * 1.2)
        r2 = C("[2, 4, 6]", 30, VERDE).next_to(l2, DOWN, buff=0.5)
        with self.voz("Mira por qué NumPy es tan importante. Si multiplicas una lista normal por dos, Python la copia dos veces. No es lo que querías."):
            self.play(FadeIn(l1))
            self.play(FadeIn(r1, shift=DOWN * 0.3))
        with self.voz("Pero con un array de NumPy, multiplica cada número por dos, todos a la vez. Esto se llama vectorización: operar con columnas enteras de golpe, sin escribir un bucle. Es muchísimo más rápido."):
            self.play(FadeIn(l2))
            self.play(FadeIn(r2, shift=DOWN * 0.3))
            self.play(Indicate(r2, color=VERDE))
        fv = self.ficha("Librería  (o módulo)", "Código que ya ha escrito otra persona y que tú traes con import para no empezar de cero.", "🧰", AMARILLO).scale(0.75).to_edge(DOWN, buff=1.05)
        with self.voz("Ficha: librería, o módulo. Código hecho por otros que traes con import, para no tener que inventar la rueda."):
            self.play(FadeIn(fv, shift=UP))
        self.limpiar()

        # ---------------- 10. ERRORES ----------------
        s = self.seccion(10, "Errores y try / except")
        self.decir("Y la última parte, muy importante: los errores. Todo el mundo, hasta los expertos, ve errores cada día. No significa que lo hagas mal. Significa que Python te está avisando de algo.")
        ce = codigo(["edad = 30", "print(edda + 1)"], 28).shift(UP * 2)
        tb = codigo(["Traceback (most recent call last):", '  File "<celda>", line 2, in <module>', "    print(edda + 1)", "NameError: name 'edda' is not defined"], 22, ROJO).next_to(ce, DOWN, buff=0.4)
        with self.voz("Mira este código. Ejecutas, y sale un mensaje rojo enorme. Se llama traceback, que significa algo así como el rastro."):
            self.play(FadeIn(ce))
            self.play(FadeIn(tb, shift=DOWN * 0.2))
        with self.voz("Truco: léelo de abajo arriba. La última línea es la importante. Te dice el tipo de error, NameError, error de nombre, y la explicación: el nombre edda no existe."):
            m = marca(tb[1][3])
            self.play(Create(m))
        with self.voz("Y un poco más arriba te dice en qué línea ha sido: la línea dos. Claro: escribimos edda en vez de edad. Una errata. Python no adivina lo que querías decir."):
            self.play(Transform(m, marca(tb[1][1])))
            self.play(Indicate(ce[1][1][6:10], color=ROJO, scale_factor=1.5))
        self.limpiar()
        errs = [
            ("SyntaxError", "falta un paréntesis, unas comillas o los dos puntos", 'print("hola"'),
            ("IndentationError", "los espacios de la izquierda están mal", "    x = 5"),
            ("NameError", "esa variable no existe (¿mal escrita?)", "print(edda)"),
            ("TypeError", "mezclas tipos que no casan", '"3" + 3'),
            ("IndexError", "pides un vagón que no existe", "frutas[10]"),
            ("KeyError", "esa clave no está en el diccionario", 'persona["peso"]'),
            ("ValueError", "el tipo es bueno pero el valor no", 'int("treinta")'),
            ("ZeroDivisionError", "dividir entre cero", "5 / 0"),
        ]
        tabla = VGroup()
        for n, d, ej in errs:
            tabla.add(VGroup(C(n, 24, ROJO), T(d, 22), C(ej, 22, GRIS)))
        for f in tabla:
            pass
        tabla.arrange(DOWN, buff=0.2)
        y0 = 2.75
        for i, f in enumerate(tabla):
            y = y0 - i * 0.62
            f[0].move_to([-6.3, y, 0], aligned_edge=LEFT)
            f[1].move_to([-2.6, y, 0], aligned_edge=LEFT)
            f[2].move_to([3.3, y, 0], aligned_edge=LEFT)
        with self.voz("Estos son los errores que más te vas a encontrar. Syntax error: has escrito algo mal, como un paréntesis sin cerrar. Indentation error: los espacios de la izquierda están mal."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in tabla[:2]], lag_ratio=0.5))
        with self.voz("Name error: esa caja no existe. Type error: mezclas tipos, como sumar texto y número."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in tabla[2:4]], lag_ratio=0.5))
        with self.voz("Index error: pides el vagón diez de un tren de tres. Key error: buscas en el diccionario una clave que no está."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in tabla[4:6]], lag_ratio=0.5))
        with self.voz("Value error: el tipo es correcto pero el valor no tiene sentido, como convertir la palabra treinta en número. Y dividir entre cero, que tampoco se puede."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in tabla[6:]], lag_ratio=0.5))
        self.limpiar()

        acro = E("🤸", 90).shift(LEFT * 4.5 + UP * 2)
        red = VGroup(*[Line(LEFT * 1.4, RIGHT * 1.4, color=GRIS).shift(DOWN * 0.15 * i) for i in range(3)],
                     *[Line(UP * 0, DOWN * 0.3, color=GRIS).shift(RIGHT * 0.35 * j) for j in range(-4, 5)]).shift(LEFT * 4.5 + DOWN * 1.4)
        with self.voz("A veces sabes que algo puede fallar. Por ejemplo, en la práctica, un fichero con un dato mal escrito. No quieres que el programa entero se pare. Para eso está try except: es la red de seguridad del trapecista."):
            self.play(FadeIn(acro), Create(red))
            self.play(acro.animate.shift(DOWN * 2.7), run_time=1, rate_func=rush_into)
            self.play(acro.animate.shift(UP * 0.4), run_time=0.4, rate_func=there_and_back)
        ct = codigo(['texto = "treinta"', "try:", "    edad = int(texto)", "except ValueError:", '    print("Eso no es un número")', "    edad = 0"], 26).shift(RIGHT * 1.7 + UP * 0.6)
        fl = ct[1]
        with self.voz("Try significa intentar. Python intenta lo de dentro: convertir el texto treinta en número. Falla, porque no son cifras."):
            self.play(FadeIn(ct))
            m = marca(VGroup(fl[1], fl[2]), AMARILLO)
            self.play(Create(m))
            self.play(Wiggle(fl[2]))
        o = salida(["Eso no es un número"], 24).next_to(ct, DOWN, buff=0.45)
        with self.voz("Pero en vez de pararse con un error rojo, salta al except, que significa excepto, o «si pasa esto». Avisa con un mensaje, pone la edad a cero, y el programa sigue tan tranquilo."):
            self.play(Transform(m, marca(VGroup(fl[3], fl[4], fl[5]), VERDE)))
            self.play(FadeIn(o, shift=DOWN * 0.2))
        self.limpiar()
        f1 = self.ficha("Excepción", "Un error que ocurre mientras el programa funciona. Si nadie lo atrapa, el programa se para.", "⚠️", ROJO).shift(UP * 1.6)
        f2 = self.ficha("try / except", "Intenta esto; si falla, haz esto otro en vez de pararte. La red de seguridad.", "🛟", VERDE).shift(DOWN * 1.4)
        with self.voz("Fichas. Excepción: así llama Python a un error que ocurre mientras el programa funciona."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y try except: intenta esto, y si falla, haz esto otro en vez de pararte. En la práctica de automatización lo vais a necesitar para los datos problemáticos."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "Programar = escribir una receta de órdenes; Python la lee de arriba abajo",
            "Jupyter / Colab: cuadernos con celdas que se ejecutan y muestran el resultado debajo",
            "Variable = caja con etiqueta.  =  guarda,  ==  compara",
            "Tipos: int (entero), float (decimal), str (texto), bool (True/False)",
            "Lista [ ] por posición desde 0 · Diccionario { } por clave",
            "if / elif / else deciden; los dos puntos y la sangría son obligatorios",
            "for recorre cada elemento; while repite mientras se cumpla algo",
            "Función: def nombre(parámetro): ... return resultado",
            "import: NumPy, pandas, Matplotlib, scikit-learn, Keras, PyTorch",
            "Errores: lee la última línea; try / except evita que se pare",
        ])
        with self.voz("Resumen. Programar es escribir una receta que Python lee de arriba abajo, en cuadernos con celdas como Colab. Las variables son cajas con etiqueta."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:3]], lag_ratio=0.4))
        with self.voz("Hay enteros, decimales, textos y booleanos. Las listas van por posición desde cero y los diccionarios por clave."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[3:5]], lag_ratio=0.4))
        with self.voz("If decide, for y while repiten, y las funciones son máquinas que reciben algo y devuelven un resultado."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[5:8]], lag_ratio=0.4))
        with self.voz("Con import traes librerías como NumPy o pandas. Y cuando salga un error, lee la última línea, y usa try except para que el programa no se pare."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[8:]], lag_ratio=0.4))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("🐍", 120), T("¡Ya sabes lo básico de Python!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Con esto ya puedes leer el código de clase y entender qué hace cada línea. Lo mejor ahora es abrir un Colab y probar estos ejemplos tú mismo. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
