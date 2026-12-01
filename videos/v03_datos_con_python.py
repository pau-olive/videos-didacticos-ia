from base import *



def C(texto, size=26, color="#e2e8f0"):
    return Text(texto, font=MONO, font_size=size, color=color)


def codigo(lineas, size=24, color="#e2e8f0", maxw=None):
    """Bloque de código. La sangría se coloca a mano para que se vea siempre."""
    cw = Text("M" * 20, font=MONO, font_size=size).width / 20
    filas = VGroup()
    for l in lineas:
        t = Text(l.strip() or " ", font=MONO, font_size=size, color=color)
        t.ind = len(l) - len(l.lstrip(" ")) if l.strip() else 0
        filas.add(t)
    filas.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    for t in filas:
        t.shift(RIGHT * t.ind * cw)
    caja = RoundedRectangle(corner_radius=0.2, width=filas.width + 0.6, height=filas.height + 0.5,
                            fill_color="#020617", fill_opacity=1, stroke_color=GRIS, stroke_width=1.5).move_to(filas)
    g = VGroup(caja, filas)
    if maxw and g.width > maxw:
        g.scale_to_fit_width(maxw)
    return g


def salida(lineas, size=22):
    filas = VGroup(*[Text(l or " ", font=MONO, font_size=size, color=VERDE) for l in lineas]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    caja = RoundedRectangle(corner_radius=0.15, width=filas.width + 0.5, height=filas.height + 0.35,
                            fill_color="#052e16", fill_opacity=1, stroke_color=VERDE, stroke_width=1.5).move_to(filas)
    return VGroup(caja, filas)


def marca(fila, color=AMARILLO):
    return SurroundingRectangle(fila, color=color, buff=0.08, stroke_width=3)


H = 0.56  # alto de cada fila de las tablas


def celda(texto, ancho, cab=False, color=WHITE, size=22):
    r = Rectangle(width=ancho, height=H, stroke_color="#475569", stroke_width=1.5,
                  fill_color="#334155" if cab else "#1e293b", fill_opacity=1)
    t = T(texto, size, color=AMARILLO if cab else color, weight=BOLD if cab else NORMAL)
    if t.width > ancho - 0.15:
        t.scale_to_fit_width(ancho - 0.15)
    t.move_to(r)
    return VGroup(r, t)


def tabla(cabecera, filas, anchos, size=22):
    """Devuelve VGroup de filas; cada fila es un VGroup de celdas (rect, texto). La fila 0 es la cabecera."""
    g = VGroup()
    for i, fila in enumerate([cabecera] + filas):
        f = VGroup(*[celda(v, a, cab=(i == 0 or j == 0 and False), size=size,
                           color=GRIS if j == 0 else WHITE) for j, (v, a) in enumerate(zip(fila, anchos))])
        f.arrange(RIGHT, buff=0)
        g.add(f)
    g.arrange(DOWN, buff=0)
    return g


def poner(scene, tab, i, j, texto, color=WHITE, rt=0.6, size=22):
    """Cambia el texto de una celda con una animación."""
    c = tab[i][j]
    n = T(texto, size, color=color)
    if n.width > c[0].width - 0.15:
        n.scale_to_fit_width(c[0].width - 0.15)
    n.move_to(c[0])
    return Transform(c[1], n, run_time=rt)


class Video(Clase):
    def construct(self):
        # ---------------- PORTADA ----------------
        self.portada("MP3 · Programació d'IA  ·  RA1  ·  Vídeo de repaso", "Datos con Python: de la tabla al modelo", "🐼")
        self.decir("Hola Pau. En este vídeo vamos a ver qué se hace con los datos antes de que una inteligencia artificial pueda aprender de ellos. Es la parte menos famosa, pero la que más tiempo ocupa en un proyecto real.")
        self.decir("Se suele decir que el ochenta por ciento del trabajo en IA es preparar los datos. Si los datos están sucios, el modelo aprende tonterías. Basura entra, basura sale.")
        self.limpiar()

        mapa = self.lista([
            ("🗂️", "1. Dataset, tabla y DataFrame"),
            ("🔍", "2. Mirar los datos con pandas"),
            ("🧽", "3. Limpiar: nulos, duplicados, tipos, texto, outliers"),
            ("🔀", "4. Filtrar, agrupar y unir tablas"),
            ("📊", "5. Gráficos"),
            ("⚙️", "6. Automatizar (práctica RA1)"),
            ("🎯", "7. Preparar los datos para el modelo"),
            ("🏗️", "8. El stack tecnológico por capas (proyecto final)"),
        ], size=28, buff=0.24)
        if mapa.height > 5.8:
            mapa.scale_to_fit_height(5.8)
        mapa.move_to(UP * 0.5)
        with self.voz("Este es el plan. Ocho pasos, siguiendo el camino que hacen los datos: desde el fichero hasta el modelo, y al final, cómo se elige toda la tecnología de un proyecto."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in mapa], lag_ratio=0.15), run_time=3.5)
        self.limpiar()

        # ---------------- 1. DATASET ----------------
        s = self.seccion(1, "Dataset, tabla y DataFrame")
        csv = VGroup(*[C(l, 26, "#e2e8f0") for l in ["nombre,edad,ciudad,gasto", "Ana,25,Barcelona,120", "Luis,40,Madrid,80", "Marta,31,Barcelona,90"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        hoja = RoundedRectangle(corner_radius=0.2, width=csv.width + 0.6, height=csv.height + 0.9, fill_color="#020617", fill_opacity=1, stroke_color=GRIS).move_to(csv).shift(UP * 0.2)
        tit = T("clientes.csv", 22, color=GRIS).next_to(hoja.get_top(), DOWN, buff=0.12)
        csv.next_to(tit, DOWN, buff=0.2)
        fich = VGroup(hoja, tit, csv).shift(UP * 0.6)
        with self.voz("Casi siempre los datos llegan en un fichero. El más típico es el CSV. Si lo abres con el bloc de notas, es esto: texto normal, con los valores separados por comas."):
            self.play(FadeIn(hoja), FadeIn(tit))
            self.play(LaggedStart(*[Write(l) for l in csv], lag_ratio=0.3), run_time=2.5)
        with self.voz("CSV significa valores separados por comas. Cada línea es un ejemplo, y las comas marcan dónde empieza cada dato."):
            comas = VGroup(*[ch for l in csv for ch in l if False])
            self.play(*[Indicate(l, color=AMARILLO, scale_factor=1.05) for l in csv])
        tab = tabla(["", "nombre", "edad", "ciudad", "gasto"],
                    [["0", "Ana", "25", "Barcelona", "120"], ["1", "Luis", "40", "Madrid", "80"], ["2", "Marta", "31", "Barcelona", "90"]],
                    [0.6, 1.6, 1.2, 2.2, 1.3]).shift(UP * 0.6)
        with self.voz("Python lee ese texto y lo convierte en una tabla, como una hoja de Excel. Esa tabla, en la librería pandas, se llama DataFrame."):
            self.play(ReplacementTransform(fich, tab), run_time=1.8)
        fila = SurroundingRectangle(tab[1], color=AZUL, buff=0.04, stroke_width=4)
        col = SurroundingRectangle(VGroup(*[f[2] for f in tab]), color=VERDE, buff=0.04, stroke_width=4)
        tf = T("fila = un ejemplo (un cliente)", 26, color=AZUL).next_to(tab, DOWN, buff=0.4)
        tc = T("columna = una característica (la edad de todos)", 26, color=VERDE).next_to(tf, DOWN, buff=0.2)
        with self.voz("Cada fila es un ejemplo: aquí, un cliente. Y cada columna es una característica de todos ellos: el nombre, la edad, la ciudad, lo que ha gastado."):
            self.play(Create(fila), FadeIn(tf))
            self.play(Create(col), FadeIn(tc))
        with self.voz("Y esta columna gris de la izquierda es el índice: el número de fila que pone pandas automáticamente, empezando, como siempre en Python, desde cero."):
            self.play(*[Indicate(f[0], color=AMARILLO) for f in tab[1:]])
        self.limpiar()
        f1 = self.ficha("Dataset", "El conjunto de datos con los que trabajas. Como una gran hoja de Excel.", "🗂️", AZUL).shift(UP * 1.6)
        f2 = self.ficha("DataFrame", "La tabla de pandas: filas (ejemplos) y columnas (características). Normalmente la variable se llama df.", "🐼", NARANJA).shift(DOWN * 1.4)
        with self.voz("Fichas. Dataset: el conjunto de datos, la hoja de Excel gigante."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("DataFrame: la tabla de pandas. Por costumbre, la variable donde se guarda se llama df, de DataFrame."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        f1 = self.ficha("CSV", "Texto con los valores separados por comas. Una línea = una fila.", "📄", VERDE).shift(UP * 1.6)
        f2 = self.ficha("JSON", "Texto con parejas \"clave\": valor, como un diccionario de Python. Lo usan mucho las webs y las APIs.", "🧾", MORADO).shift(DOWN * 1.4)
        with self.voz("Y los dos formatos de fichero que pide la práctica. CSV: valores separados por comas."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y JSON: texto organizado en parejas de clave y valor, igual que un diccionario de Python. Es el formato que usan las webs para mandarse datos."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 2. EXPLORAR ----------------
        s = self.seccion(2, "Mirar los datos con pandas")
        self.decir("Antes de tocar nada, hay que mirar los datos. Esto se llama EDA, análisis exploratorio de datos. Es como cuando llegas a una casa nueva y abres todos los armarios antes de ordenar.")
        CAB = ["", "nombre", "edad", "ciudad", "gasto"]
        SUCIA = [["0", "Ana", "25", "Barcelona", "120"],
                 ["1", "Luis", "NaN", "\" madrid\"", "80"],
                 ["2", "Marta", "31", "Barcelona", "90"],
                 ["3", "Luis", "NaN", "\" madrid\"", "80"],
                 ["4", "Pedro", "300", "BARCELONA", "60"],
                 ["5", "Sara", "\"29\"", "Madrid", "70"]]
        ANCH = [0.55, 1.3, 1.05, 2.05, 1.05]
        tab = tabla(CAB, SUCIA, ANCH).scale(0.95).to_edge(LEFT, buff=0.4).shift(UP * 0.3)
        c = codigo(["import pandas as pd", 'df = pd.read_csv("clientes.csv")', "df.head()"], 22, maxw=6.3).to_edge(RIGHT, buff=0.35).shift(UP * 1.9)
        with self.voz("Primero importamos pandas con su apodo, pd. Y con read csv, leer CSV, cargamos el fichero en un DataFrame llamado df. Para Excel existe read excel, y para JSON, read json."):
            self.play(FadeIn(c))
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.1) for f in tab], lag_ratio=0.15), run_time=2)
        with self.voz("Head significa cabeza: te enseña las primeras filas, cinco por defecto, para echar un vistazo rápido. Es lo primero que se hace siempre."):
            self.play(Create(marca(c[1][2])))
            self.play(*[Indicate(f, color=AZUL, scale_factor=1.03) for f in tab[1:6]])
        o = salida(["nombre   object", "edad     object  ← ¡texto!", "ciudad   object", "gasto    int64", "valores no nulos: edad 4 de 6"], 20).to_edge(RIGHT, buff=0.35).shift(DOWN * 0.6)
        with self.voz("Info te da la ficha técnica: cuántas filas hay, de qué tipo es cada columna, y cuántos valores hay de verdad. Aquí ya vemos dos problemas."):
            self.play(Transform(c, codigo(["df.info()"], 22).move_to(c).align_to(c, RIGHT)))
            self.play(FadeIn(o, shift=LEFT * 0.2))
        with self.voz("Uno: la edad sale como object, que en pandas quiere decir texto. Debería ser un número. Y dos: solo hay cuatro edades de seis. Faltan datos."):
            self.play(Indicate(o[1][1], color=ROJO))
            self.play(Indicate(o[1][4], color=ROJO))
        self.play(FadeOut(o))
        o = salida(["count    6", "mean    83.3   (la media)", "min     60", "max    120"], 20).to_edge(RIGHT, buff=0.35).shift(DOWN * 0.6)
        with self.voz("Describe, describir, te da las estadísticas de las columnas numéricas: cuántos hay, la media, el mínimo, el máximo. Así detectas valores raros: una edad máxima de trescientos, por ejemplo, canta mucho."):
            self.play(Transform(c, codigo(["df.describe()"], 22).move_to(c).align_to(c, RIGHT)))
            self.play(FadeIn(o, shift=LEFT * 0.2))
        self.play(FadeOut(o))
        o = salida(["Barcelona    2", "\" madrid\"    2", "BARCELONA    1", "Madrid       1"], 20).to_edge(RIGHT, buff=0.35).shift(DOWN * 0.6)
        with self.voz("Y value counts cuenta cuántas veces sale cada valor. Mira la ciudad: salen cuatro ciudades distintas, pero en realidad solo hay dos, Barcelona y Madrid, escritas de formas diferentes."):
            self.play(Transform(c, codigo(['df["ciudad"].value_counts()'], 22).move_to(c).align_to(c, RIGHT)))
            self.play(FadeIn(o, shift=LEFT * 0.2))
            self.play(*[Indicate(f[3], color=ROJO) for f in tab[1:]])
        self.limpiar()
        f1 = self.ficha("EDA (análisis exploratorio)", "Mirar los datos antes de tocarlos: cuántos hay, de qué tipo, qué falta y qué es raro.", "🔍", AZUL).shift(UP * 1.6)
        f2 = self.ficha("head · info · describe · value_counts", "Primeras filas · ficha técnica · estadísticas · contar cada valor.", "🐼", NARANJA).shift(DOWN * 1.4)
        with self.voz("Fichas. EDA: mirar antes de tocar."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y las cuatro herramientas para mirar: head, primeras filas. Info, ficha técnica. Describe, estadísticas. Y value counts, contar cada valor."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 3. LIMPIAR ----------------
        s = self.seccion(3, "Limpiar los datos")
        tab = tabla(CAB, SUCIA, ANCH).to_edge(LEFT, buff=0.4).shift(DOWN * 0.1)
        with self.voz("Ahora vamos a limpiar esta tabla paso a paso. Tiene cinco problemas típicos escondidos. Fíjate bien en ella."):
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.1) for f in tab], lag_ratio=0.12), run_time=2)
        X0 = 3.55

        def paso(lineas, titulo, color=AMARILLO):
            t = T(titulo, 30, color=color, weight=BOLD).move_to([X0, 2.5, 0])
            cc = codigo(lineas, 22, maxw=5.9).next_to(t, DOWN, buff=0.35)
            return VGroup(t, cc)

        # 3.1 nulos
        p = paso(["df.isna().sum()", "# edad    2"], "1 · Valores nulos", ROJO)
        nulos = [tab[2][2], tab[4][2]]
        with self.voz("Problema uno: datos que faltan. Pandas los marca como NaN, que significa «no es un número»: es una casilla vacía. Con isna punto sum cuentas cuántos hay en cada columna."):
            self.play(FadeIn(p))
            self.play(*[c[0].animate.set_fill(ROJO, opacity=0.45) for c in nulos])
        opc = VGroup(T("• borrar la fila: dropna()", 24), T("• rellenar: fillna(media o mediana)", 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(p, DOWN, buff=0.4)
        with self.voz("Hay dos opciones: borrar esas filas, con dropna, o rellenar el hueco con un valor razonable, con fillna. Por ejemplo, la media o la mediana de la columna. Lo rellenaremos al final, cuando el resto esté limpio."):
            self.play(FadeIn(opc, shift=UP * 0.2))
        self.play(FadeOut(p), FadeOut(opc))

        # 3.2 duplicados
        p = paso(["df = df.drop_duplicates()"], "2 · Duplicados", NARANJA)
        with self.voz("Problema dos: filas repetidas. Luis aparece dos veces, idéntico. Si lo dejamos, contaríamos su gasto dos veces. Drop duplicates, que significa tirar los duplicados, se queda solo con uno."):
            self.play(FadeIn(p))
            self.play(Indicate(tab[2], color=NARANJA, scale_factor=1.03), Indicate(tab[4], color=NARANJA, scale_factor=1.03))
            self.play(tab[4].animate.set_opacity(0.15))
            fila4 = tab[4]
            self.play(FadeOut(fila4, shift=RIGHT), VGroup(tab[5], tab[6]).animate.shift(UP * H))
            tab.remove(fila4)
        nota = T("el índice 3 desaparece: pandas no renumera", 22, color=GRIS).next_to(p, DOWN, buff=0.35)
        self.play(FadeIn(nota))
        self.play(FadeOut(p), FadeOut(nota))
        # ahora tab: 0 cab, 1 Ana, 2 Luis, 3 Marta, 4 Pedro, 5 Sara

        # 3.3 tipos
        p = paso(['df["edad"] = pd.to_numeric(df["edad"])'], "3 · Tipos incorrectos", AZUL)
        with self.voz("Problema tres: tipos incorrectos. La edad de Sara está entre comillas: es el texto veintinueve, no el número. Con to numeric convertimos la columna a número. Para otros casos existe astype, y para fechas, to datetime."):
            self.play(FadeIn(p))
            self.play(tab[5][2][0].animate.set_fill(AZUL, opacity=0.45))
            self.play(poner(self, tab, 5, 2, "29"))
            self.play(tab[5][2][0].animate.set_fill("#1e293b", opacity=1))
        self.play(FadeOut(p))

        # 3.4 texto
        p = paso(['df["ciudad"] = (df["ciudad"]', "    .str.strip().str.lower())"], "4 · Texto inconsistente", MORADO)
        with self.voz("Problema cuatro: texto inconsistente. Barcelona en mayúsculas, madrid con un espacio delante. Para el ordenador son ciudades distintas."):
            self.play(FadeIn(p))
            self.play(*[Indicate(f[3], color=MORADO) for f in tab[1:]])
        with self.voz("Strip, que significa pelar, quita los espacios de los lados. Y lower pone todo en minúsculas. Ahora todas se escriben igual."):
            self.play(*[poner(self, tab, i, 3, v) for i, v in zip(range(1, 6), ["barcelona", "madrid", "barcelona", "barcelona", "madrid"])])
        self.play(FadeOut(p))

        # 3.5 outliers
        p = paso(['df.loc[df["edad"] > 110, "edad"] = None'], "5 · Outliers (valores raros)", AMARILLO)
        with self.voz("Problema cinco: valores imposibles. Pedro tiene trescientos años. Seguramente querían poner treinta, pero no lo sabemos. Un valor que se sale muchísimo de lo normal se llama outlier, o valor atípico."):
            self.play(FadeIn(p))
            self.play(tab[4][2][0].animate.set_fill(AMARILLO, opacity=0.45))
        with self.voz("Aquí decidimos convertirlo en vacío, porque es imposible. Ojo: no todos los valores raros son errores. Un cliente que gasta mucho puede ser real. Hay que pensar cada caso y explicarlo."):
            self.play(poner(self, tab, 4, 2, "NaN"), tab[4][2][0].animate.set_fill(ROJO, opacity=0.45))
        self.play(FadeOut(p))

        # 3.6 rellenar
        p = paso(['med = df["edad"].median()   # 29', 'df["edad"] = df["edad"].fillna(med)'], "Y ahora: rellenar los nulos", VERDE)
        orden = VGroup(*[T(x, 30, color=c) for x, c in [("25", WHITE), ("29", AMARILLO), ("31", WHITE)]]).arrange(RIGHT, buff=0.4).next_to(p, DOWN, buff=0.4)
        with self.voz("Ya podemos rellenar los huecos. Usamos la mediana: ordenas las edades que quedan, veinticinco, veintinueve, treinta y uno, y coges la del medio. Veintinueve."):
            self.play(FadeIn(p))
            self.play(FadeIn(orden))
            self.play(Indicate(orden[1], scale_factor=1.5))
        with self.voz("Se usa la mediana y no la media porque los valores extremos no la engañan. Y rellenamos los dos huecos con veintinueve."):
            self.play(poner(self, tab, 2, 2, "29", VERDE), poner(self, tab, 4, 2, "29", VERDE),
                      tab[2][2][0].animate.set_fill("#1e293b", opacity=1), tab[4][2][0].animate.set_fill("#1e293b", opacity=1))
        self.play(FadeOut(p), FadeOut(orden))
        ok = VGroup(E("✨", 60), T("¡Tabla limpia!", 36, color=VERDE, weight=BOLD)).arrange(RIGHT, buff=0.3).move_to([X0, 0.6, 0])
        with self.voz("Y ya está: tabla limpia. Cinco problemas, cinco herramientas. Esto es lo que vas a hacer en todas las prácticas, una y otra vez."):
            self.play(Create(SurroundingRectangle(tab, color=VERDE, buff=0.06, stroke_width=4)), FadeIn(ok, scale=0.7))
        self.limpiar()
        f1 = self.ficha("NaN (valor nulo)", "Una casilla vacía: falta el dato. Se cuenta con isna() y se arregla con dropna() o fillna().", "🕳️", ROJO).shift(UP * 1.6)
        f2 = self.ficha("Outlier (valor atípico)", "Un valor que se sale muchísimo de lo normal. Puede ser un error (edad 300) o algo real pero raro.", "🦒", AMARILLO).shift(DOWN * 1.4)
        with self.voz("Fichas. NaN: casilla vacía."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Outlier: el valor que se sale muchísimo de lo normal, como una jirafa en una foto de clase. A veces es un error y a veces no."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        f1 = self.ficha("Mediana", "El valor del medio cuando ordenas los números. No se deja engañar por los extremos.", "⚖️", VERDE).shift(UP * 1.6)
        f2 = self.ficha("Media", "Sumar todo y dividir entre cuántos hay. Un solo valor enorme la desequilibra.", "➗", AZUL).shift(DOWN * 1.4)
        with self.voz("Mediana: el valor del medio de la fila ordenada."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y media: sumar todo y dividir. Si en un bar de cinco personas entra un millonario, la media de dinero se dispara, pero la mediana casi no se mueve."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 4. TRANSFORMAR ----------------
        s = self.seccion(4, "Filtrar, agrupar y unir tablas")
        LIMPIA = [["0", "Ana", "25", "barcelona", "120"], ["1", "Luis", "29", "madrid", "80"], ["2", "Marta", "31", "barcelona", "90"],
                  ["4", "Pedro", "29", "barcelona", "60"], ["5", "Sara", "29", "madrid", "70"]]
        tab = tabla(CAB, LIMPIA, ANCH).to_edge(LEFT, buff=0.4).shift(UP * 0.2)
        c = codigo(['df[df["gasto"] > 75]'], 24).move_to([X0, 2.2, 0])
        with self.voz("Con la tabla limpia ya podemos sacarle información. Primero, filtrar: quedarte solo con las filas que cumplen algo. Por ejemplo, los clientes que han gastado más de setenta y cinco euros."):
            self.play(FadeIn(tab), FadeIn(c))
        with self.voz("Se lee así: de df, dame las filas donde el gasto sea mayor que setenta y cinco. Pandas hace la pregunta a cada fila a la vez, y se queda con las que dicen True."):
            vf = VGroup(*[T(v, 22, color=VERDE if v == "True" else ROJO) for v in ["True", "True", "True", "False", "False"]])
            for v, f in zip(vf, tab[1:]):
                v.next_to(f, RIGHT, buff=0.2)
            self.play(LaggedStart(*[FadeIn(v) for v in vf], lag_ratio=0.2))
            self.play(tab[4].animate.set_opacity(0.2), tab[5].animate.set_opacity(0.2))
        self.play(FadeOut(vf), tab[4].animate.set_opacity(1), tab[5].animate.set_opacity(1), FadeOut(c))
        c = codigo(['df.groupby("ciudad")["gasto"].mean()'], 22, maxw=6).move_to([X0, 2.2, 0])
        with self.voz("Segundo: agrupar. Groupby significa agrupar por. Aquí: agrupa los clientes por ciudad, y de cada grupo calcula la media del gasto."):
            self.play(FadeIn(c))
            for i in (1, 3, 4):
                tab[i].generate_target()
            self.play(*[tab[i][3][0].animate.set_fill(AZUL, opacity=0.5) for i in (1, 3, 4)],
                      *[tab[i][3][0].animate.set_fill(NARANJA, opacity=0.5) for i in (2, 5)])
        g1 = VGroup(*[T(v, 30, color=AZUL) for v in ["120", "90", "60"]]).arrange(RIGHT, buff=0.35).move_to([X0, 0.9, 0])
        g2 = VGroup(*[T(v, 30, color=NARANJA) for v in ["80", "70"]]).arrange(RIGHT, buff=0.35).move_to([X0, -0.6, 0])
        l1 = T("barcelona", 24, color=AZUL).next_to(g1, LEFT, buff=0.4)
        l2 = T("madrid", 24, color=NARANJA).next_to(g2, LEFT, buff=0.4)
        with self.voz("Es como separar la ropa por colores. Barcelona: ciento veinte, noventa y sesenta. Madrid: ochenta y setenta."):
            self.play(FadeIn(l1), *[TransformFromCopy(tab[i][4][1], g) for i, g in zip((1, 3, 4), g1)], run_time=1.2)
            self.play(FadeIn(l2), *[TransformFromCopy(tab[i][4][1], g) for i, g in zip((2, 5), g2)], run_time=1.2)
        r1 = T("media 90", 30, color=AZUL, weight=BOLD).next_to(l1, RIGHT, buff=0.4)
        r2 = T("media 75", 30, color=NARANJA, weight=BOLD).next_to(l2, RIGHT, buff=0.4)
        with self.voz("Y cada montón se resume en un solo número. La media de Barcelona es noventa, y la de Madrid, setenta y cinco. Además de mean, la media, existen sum, count, max, y agg para hacer varias a la vez."):
            self.play(Transform(g1, r1))
            self.play(Transform(g2, r2))
        self.limpiar()
        tab = tabla(CAB[1:], [f[1:] for f in LIMPIA], ANCH[1:]).scale(0.9).to_edge(LEFT, buff=0.3).shift(UP * 0.3)
        t2 = tabla(["ciudad", "comunidad"], [["barcelona", "Cataluña"], ["madrid", "Madrid"]], [1.8, 1.8]).scale(0.9).to_edge(RIGHT, buff=0.4).shift(UP * 1.5)
        c = codigo(['df = df.merge(ciudades, on="ciudad")'], 22, maxw=6).to_edge(RIGHT, buff=0.3).shift(DOWN * 0.4)
        with self.voz("Tercero: unir tablas. Muchas veces la información está repartida en dos tablas. Aquí tenemos otra tabla que dice a qué comunidad pertenece cada ciudad."):
            self.play(FadeIn(tab), FadeIn(t2))
        with self.voz("Merge, que significa fusionar, junta las dos usando una columna que tienen en común, la ciudad. Es como emparejar calcetines: busca en cada fila su pareja en la otra tabla."):
            self.play(FadeIn(c))
            nueva = VGroup(*[celda(v, 1.8, cab=(i == 0)) for i, v in enumerate(["comunidad", "Cataluña", "Madrid", "Cataluña", "Cataluña", "Madrid"])]).arrange(DOWN, buff=0).scale(0.9)
            nueva.next_to(tab, RIGHT, buff=0)
            self.play(FadeIn(nueva[0]))
            for i, ci in zip(range(1, 6), [1, 2, 1, 1, 2]):
                self.play(Indicate(t2[ci], color=AMARILLO, scale_factor=1.05), TransformFromCopy(t2[ci][1], nueva[i]), run_time=0.5)
        self.limpiar()
        c = codigo(['df["gasto_iva"] = df["gasto"] * 1.21'], 24, maxw=10).shift(UP * 1)
        with self.voz("Y también puedes crear columnas nuevas a partir de otras. Por ejemplo, el gasto con IVA: la columna gasto multiplicada por uno coma veintiuno. Pandas lo hace en todas las filas a la vez, sin bucles. Eso es la vectorización."):
            self.play(FadeIn(c))
            fl = VGroup(*[VGroup(T(a, 26), T("→", 26, color=GRIS), T(b, 26, color=VERDE)).arrange(RIGHT, buff=0.25) for a, b in [("120", "145.2"), ("80", "96.8"), ("90", "108.9")]]).arrange(DOWN, buff=0.2).shift(DOWN * 1)
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in fl], lag_ratio=0.1))
        self.limpiar()

        # ---------------- 5. GRÁFICOS ----------------
        s = self.seccion(5, "Gráficos")
        self.decir("Una tabla de un millón de filas no se puede leer. Pero un dibujo, sí. Por eso se hacen gráficos, con Matplotlib, o con pandas directamente, que usa Matplotlib por debajo.")
        ax = Axes(x_range=[0, 320, 50], y_range=[0, 4, 1], x_length=6, y_length=3.4, tips=False, axis_config={"color": GRIS}).shift(LEFT * 3 + DOWN * 0.2)
        bars = VGroup()
        for x, h in [(25, 1), (29, 2), (31, 1), (300, 1)]:
            b = Rectangle(width=0.22, height=ax.c2p(0, h)[1] - ax.c2p(0, 0)[1], fill_color=AZUL if x < 200 else ROJO, fill_opacity=0.9, stroke_width=0)
            b.move_to(ax.c2p(x, 0), aligned_edge=DOWN)
            bars.add(b)
        th = T("Histograma de edades", 26, color=AZUL).next_to(ax, UP, buff=0.2)
        xl = T("edad", 20, color=GRIS).next_to(ax, DOWN, buff=0.1)
        ch = codigo(['df["edad"].hist()'], 22).next_to(th, UP, buff=0.2)
        with self.voz("El histograma cuenta cuántos valores caen en cada tramo. Mira las edades antes de limpiar: casi todas juntas, y una barrita sola, muy lejos, en trescientos. El outlier se ve de un vistazo."):
            self.play(FadeIn(ch), Create(ax), FadeIn(th), FadeIn(xl))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.3), run_time=2)
            self.play(Indicate(bars[3], color=ROJO, scale_factor=1.6))
        ax2 = Axes(x_range=[0, 3, 1], y_range=[0, 100, 25], x_length=4, y_length=3.4, tips=False, axis_config={"color": GRIS}).shift(RIGHT * 3.6 + DOWN * 0.2)
        b1 = Rectangle(width=0.9, height=ax2.c2p(0, 90)[1] - ax2.c2p(0, 0)[1], fill_color=AZUL, fill_opacity=0.9, stroke_width=0).move_to(ax2.c2p(1, 0), aligned_edge=DOWN)
        b2 = Rectangle(width=0.9, height=ax2.c2p(0, 75)[1] - ax2.c2p(0, 0)[1], fill_color=NARANJA, fill_opacity=0.9, stroke_width=0).move_to(ax2.c2p(2, 0), aligned_edge=DOWN)
        lb = VGroup(T("barcelona", 20).next_to(b1, DOWN, buff=0.15), T("madrid", 20).next_to(b2, DOWN, buff=0.15))
        tb = T("Gasto medio por ciudad", 26, color=NARANJA).next_to(ax2, UP, buff=0.2)
        cb = codigo(['df.groupby("ciudad")["gasto"]', '  .mean().plot(kind="bar")'], 18).next_to(tb, UP, buff=0.2)
        with self.voz("Y el de barras sirve para comparar grupos. El resultado del groupby de antes, dibujado: Barcelona gasta más que Madrid. Hay también gráficos de líneas, para ver cosas en el tiempo, y de puntos, para ver si dos columnas van juntas."):
            self.play(FadeIn(cb), Create(ax2), FadeIn(tb))
            self.play(GrowFromEdge(b1, DOWN), GrowFromEdge(b2, DOWN), FadeIn(lb))
        self.limpiar()

        # ---------------- 6. AUTOMATIZAR ----------------
        s = self.seccion(6, "Automatizar (práctica RA1)")
        self.decir("Imagina que cada lunes te llega un fichero nuevo con datos de una tienda, y tienes que hacer siempre la misma limpieza y el mismo informe. Hacerlo a mano cada semana es un rollo y te equivocarías. Lo mejor: automatizarlo.")
        self.decir("De eso va la primera práctica del RA1: un programa que lee ficheros, los valida, los procesa y genera un resultado, y que funcione con cualquier fichero parecido sin tocar el código. Sin machine learning.")
        etapas = ["cargar", "validar", "limpiar", "procesar", "guardar"]
        cols = [AZUL, ROJO, MORADO, NARANJA, VERDE]
        cajas = VGroup()
        for e, col in zip(etapas, cols):
            r = RoundedRectangle(corner_radius=0.15, width=1.85, height=0.9, fill_color=col, fill_opacity=0.25, stroke_color=col, stroke_width=3)
            cajas.add(VGroup(r, C(e, 22, WHITE).move_to(r)))
        cajas.arrange(RIGHT, buff=0.42).shift(UP * 0.2)
        fls = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.05, color=GRIS, stroke_width=3, max_tip_length_to_length_ratio=0.35) for a, b in zip(cajas[:-1], cajas[1:])])
        with self.voz("La práctica os pide dividir el programa en funciones, cada una con un solo trabajo. Como una cadena de montaje: cargar, validar, limpiar, procesar y guardar."):
            self.play(LaggedStart(*[FadeIn(c_, shift=RIGHT * 0.2) for c_ in cajas], lag_ratio=0.3), Create(fls), run_time=3)
        fichs = VGroup(VGroup(E("📄", 50), T("tienda_A.csv", 18)).arrange(DOWN, buff=0.08),
                       VGroup(E("🧾", 50), T("tienda_B.json", 18)).arrange(DOWN, buff=0.08)).arrange(DOWN, buff=0.3).next_to(cajas, UP, buff=0.5).align_to(cajas, LEFT)
        res = VGroup(E("📋", 50), T("resultado.json", 18)).arrange(DOWN, buff=0.08).next_to(cajas, DOWN, buff=0.45).align_to(cajas, RIGHT)
        with self.voz("Entran dos ficheros: uno en CSV y otro en JSON. Las funciones cargar csv y cargar json los convierten a la misma estructura, y a partir de ahí, el resto del programa es igual para los dos."):
            self.play(FadeIn(fichs, shift=DOWN * 0.2))
            for f in fichs:
                copia = f[0].copy()
                self.play(copia.animate.move_to(cajas[0]).scale(0.6), run_time=0.6)
                self.play(copia.animate.move_to(cajas[-1]).scale(0.8), run_time=1.6, rate_func=linear)
                self.play(FadeOut(copia), run_time=0.2)
            self.play(FadeIn(res, shift=DOWN * 0.2))
        self.limpiar()
        c = codigo(["def cargar(ruta):", '    if ruta.suffix == ".csv":', "        return pd.read_csv(ruta)", "    return pd.read_json(ruta)", "",
                    "for ruta in Path(\"datos\").glob(\"*\"):", "    try:", "        df = limpiar(cargar(ruta))", "        guardar(resumen(df))",
                    "    except Exception as e:", '        print("Fallo en", ruta, e)'], 22, maxw=8.5).shift(LEFT * 2 + UP * 0.45)
        fl = c[1]
        with self.voz("Así se ve en código. La función cargar mira la extensión del fichero: si acaba en punto csv, usa read csv. Si no, read json."):
            self.play(FadeIn(c))
            m = marca(VGroup(*fl[0:4]))
            self.play(Create(m))
        with self.voz("Y el bucle for recorre todos los ficheros de la carpeta datos. Path, de la librería pathlib, es la forma moderna de manejar rutas de ficheros. Cada fichero pasa por la cadena de montaje."):
            self.play(Transform(m, marca(VGroup(*fl[5:9]))))
        with self.voz("Y todo dentro de un try except: si un fichero viene roto, el programa avisa y sigue con el siguiente, en vez de pararse. La práctica dice justo eso: el programa no debe terminar con un error ante un dato incorrecto."):
            self.play(Transform(m, marca(VGroup(*fl[6:11]), VERDE)))
        crn = VGroup(E("⏰", 70), T("cron: ejecútalo\nsolo cada lunes\na las 8:00", 24)).arrange(DOWN, buff=0.2).shift(RIGHT * 4.9 + UP * 0.5)
        with self.voz("Y el último paso: que se ejecute solo. En Linux se usa cron, que es como un despertador para programas: cada lunes a las ocho, ejecuta mi script. Un script es simplemente un fichero de Python que se ejecuta de principio a fin."):
            self.play(FadeIn(crn, shift=LEFT * 0.3))
        self.limpiar()
        req = self.lista([("📄", "Leer CSV y JSON y pasarlos a una estructura común"),
                          ("🛡️", "Validar: campos que faltan, vacíos, tipos, valores sin sentido"),
                          ("🔢", "Al menos 4 operaciones útiles (estadísticas, filtros, contar...)"),
                          ("🧩", "Dividido en funciones, en main.py y funciones.py"),
                          ("📁", "Probar con 2 datasets, uno con datos problemáticos"),
                          ("📝", "README explicando las decisiones · sin machine learning")], size=26, buff=0.3).move_to(UP * 0.5)
        if req.width > 12.8:
            req.scale_to_fit_width(12.8)
        with self.voz("Resumen de lo que pide la práctica. Leer CSV y JSON. Validar los datos problemáticos, como un stock de menos veinticinco o una edad escrita con letras. Y hacer al menos cuatro operaciones útiles."):
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in req[:3]], lag_ratio=0.4), run_time=2.5)
        with self.voz("Todo dividido en funciones, probado con dos datasets, y un README, un documento corto, explicando qué decidiste hacer con cada dato malo y por qué."):
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in req[3:]], lag_ratio=0.4), run_time=2.5)
        self.limpiar()
        f1 = self.ficha("Automatizar", "Que un programa haga solo una tarea repetitiva, siempre igual y sin equivocarse.", "⚙️", AZUL).shift(UP * 1.6)
        f2 = self.ficha("Script", "Un fichero .py que se ejecuta entero de principio a fin, sin cuaderno.", "📜", VERDE).shift(DOWN * 1.4)
        with self.voz("Fichas. Automatizar: que el programa haga solo la tarea repetitiva."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Script: un fichero punto py que se ejecuta entero, de principio a fin. A diferencia del cuaderno, no va por celdas."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 7. PREPARAR PARA ML ----------------
        s = self.seccion(7, "Preparar los datos para el modelo")
        self.decir("Ahora sí, el último paso antes de que un modelo aprenda. Vamos a añadir una columna: si el cliente volvió a comprar o no. Eso es lo que queremos que el modelo adivine.")
        CAB2 = ["edad", "ciudad", "gasto", "vuelve"]
        D2 = [["25", "barcelona", "120", "sí"], ["29", "madrid", "80", "no"], ["31", "barcelona", "90", "sí"], ["29", "barcelona", "60", "no"], ["29", "madrid", "70", "sí"]]
        A2 = [1.1, 2.0, 1.2, 1.2]
        tab = tabla(CAB2, D2, A2).shift(LEFT * 2.5 + UP * 0.4)
        self.play(FadeIn(tab))
        xr = SurroundingRectangle(VGroup(*[VGroup(*f[:3]) for f in tab]), color=AZUL, buff=0.05, stroke_width=5)
        yr = SurroundingRectangle(VGroup(*[f[3] for f in tab]), color=VERDE, buff=0.05, stroke_width=5)
        xt = T("X  (características)", 26, color=AZUL).next_to(xr, UP, buff=0.15)
        yt = T("y  (objetivo)", 26, color=VERDE).next_to(yr, UP, buff=0.15).shift(RIGHT * 0.4)
        cxy = codigo(['X = df[["edad", "ciudad", "gasto"]]', 'y = df["vuelve"]'], 20, maxw=5.2).to_edge(RIGHT, buff=0.3).shift(UP * 0.4)
        with self.voz("Primero se separa la tabla en dos. X mayúscula: las características, los datos que el modelo puede mirar. Como las pistas de un acertijo."):
            self.play(Create(xr), FadeIn(xt))
        with self.voz("E y minúscula: el objetivo, la respuesta que queremos que aprenda a adivinar. También se llama etiqueta o target. Es la solución del acertijo."):
            self.play(Create(yr), FadeIn(yt))
            self.play(FadeIn(cxy))
        self.limpiar()

        # one-hot
        oh = tabla(["ciudad"], [["barcelona"], ["madrid"], ["barcelona"]], [2.0]).shift(LEFT * 4 + UP * 0.4)
        oh2 = tabla(["ciudad_barcelona", "ciudad_madrid"], [["1", "0"], ["0", "1"], ["1", "0"]], [2.6, 2.6]).shift(RIGHT * 2.3 + UP * 0.4)
        fa = Arrow(oh.get_right(), oh2.get_left(), color=AMARILLO, buff=0.3)
        with self.voz("Problema: los modelos solo entienden números. ¿Qué hacemos con la ciudad, que es texto? La técnica se llama one-hot, que significa algo así como «uno encendido»."):
            self.play(FadeIn(oh))
        with self.voz("Se crea una columna por cada ciudad posible, y en cada fila se enciende con un uno la que toca y las demás quedan a cero. Como un panel de interruptores donde solo uno está encendido."):
            self.play(GrowArrow(fa), FadeIn(oh2[0]))
            for i in range(1, 4):
                self.play(TransformFromCopy(oh[i], oh2[i]), run_time=0.6)
                on = oh2[i][0] if i != 2 else oh2[i][1]
                self.play(on[0].animate.set_fill(AMARILLO, opacity=0.5), run_time=0.3)
        coh = codigo(['pd.get_dummies(df, columns=["ciudad"])'], 22).shift(DOWN * 1.9)
        with self.voz("En pandas se hace con get dummies, y en scikit-learn con OneHotEncoder. ¿Por qué no poner simplemente Barcelona uno y Madrid dos? Porque el modelo pensaría que Madrid es el doble que Barcelona, y eso no tiene sentido."):
            self.play(FadeIn(coh))
        self.limpiar()

        # escalado
        self.decir("Siguiente: el escalado. Mira las columnas: la edad va de veinticinco a treinta y uno, y el gasto de sesenta a ciento veinte. Están en escalas distintas.")
        g = VGroup(T("gasto", 28, color=NARANJA), *[T(v, 30) for v in ["120", "80", "90", "60", "70"]]).arrange(DOWN, buff=0.25).shift(LEFT * 4.5 + UP * 0.2)
        with self.voz("Algunos modelos, como KNN, K-means o las redes neuronales, miden distancias. Y si una columna tiene números mucho más grandes, el modelo cree que es más importante, aunque no lo sea. Es como comparar metros con milímetros."):
            self.play(FadeIn(g))
        fmm = T("MinMaxScaler:  (x − mín) ÷ (máx − mín)", 28, color=AMARILLO).shift(RIGHT * 1.6 + UP * 2.2)
        ej = T("(90 − 60) ÷ (120 − 60) = 0.5", 28).next_to(fmm, DOWN, buff=0.35)
        with self.voz("La primera forma es MinMaxScaler. Lo pasa todo a una escala de cero a uno. El mínimo se convierte en cero, el máximo en uno, y el resto queda en medio. Noventa, que está a mitad de camino, se convierte en cero coma cinco."):
            self.play(Write(fmm))
            self.play(FadeIn(ej))
            nuevos = ["1", "0.33", "0.5", "0", "0.17"]
            self.play(*[Transform(g[i + 1], T(v, 30, color=VERDE).move_to(g[i + 1])) for i, v in enumerate(nuevos)], run_time=1.5)
        recta = NumberLine(x_range=[-2, 2, 1], length=6, color=GRIS, include_numbers=False).shift(RIGHT * 1.6 + DOWN * 1.1)
        nums = VGroup(*[T(str(v), 20, color=GRIS).next_to(recta.n2p(v), DOWN, buff=0.15) for v in [-2, -1, 0, 1, 2]])
        pts = VGroup(*[Dot(recta.n2p(x), color=AZUL, radius=0.1) for x in [1.9, 1.3, 1.6, 0.9, 1.1]])
        tss = T("StandardScaler: centra en 0, separación típica 1", 24, color=AZUL).next_to(recta, UP, buff=0.35)
        with self.voz("La segunda es StandardScaler. Mueve los datos para que la media quede en cero, y los aprieta o estira para que su desviación, lo separados que están, valga uno. Los valores quedan repartidos alrededor de cero."):
            self.play(Create(recta), FadeIn(nums), FadeIn(tss), FadeIn(pts))
            self.play(*[p.animate.move_to(recta.n2p(x)) for p, x in zip(pts, [1.6, -0.4, 0.4, -1.3, -0.4])], run_time=1.8)
        self.limpiar()

        # train/test
        filas = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.08, width=3, height=0.42, fill_color=AZUL, fill_opacity=0.5, stroke_width=1), T(f"cliente {i + 1}", 18)) for i in range(10)])
        for f in filas:
            f[1].move_to(f[0])
        filas.arrange(DOWN, buff=0.08).shift(LEFT * 4.3 + UP * 0.45)
        with self.voz("Y ahora, lo más importante: separar los datos para estudiar y para el examen. Se hace con train test split, que significa dividir en entrenamiento y prueba."):
            self.play(LaggedStart(*[FadeIn(f) for f in filas], lag_ratio=0.08))
        orden = [3, 7, 0, 9, 5, 1, 8, 2, 6, 4]
        self.play(*[filas[i].animate.move_to(filas[j].get_center()) for j, i in enumerate(orden)], run_time=1.2)
        tr_ = VGroup(*[filas[i] for i in orden[:8]])
        te_ = VGroup(*[filas[i] for i in orden[8:]])
        ttr = T("train 80%: para estudiar", 26, color=AZUL)
        tte = T("test 20%: el examen", 26, color=ROJO)
        with self.voz("Primero se barajan las filas, como un mazo de cartas. Luego, el ochenta por ciento va a train: los ejercicios para estudiar. Y el veinte por ciento va a test: el examen final, con preguntas que el modelo no ha visto nunca."):
            self.play(tr_.animate.arrange(DOWN, buff=0.08).move_to(RIGHT * 0.2 + UP * 0.9),
                      te_.animate.arrange(DOWN, buff=0.08).move_to(RIGHT * 4.6 + UP * 1.6), run_time=1.5)
            self.play(*[f[0].animate.set_fill(ROJO, opacity=0.5) for f in te_])
            ttr.next_to(tr_, LEFT, buff=0.3)
            tte.next_to(te_, DOWN, buff=0.3)
            self.play(FadeIn(ttr), FadeIn(tte))
        cs = codigo(["X_train, X_test, y_train, y_test = train_test_split(", "    X, y, test_size=0.2, random_state=42, stratify=y)"], 18, maxw=7).move_to(RIGHT * 2.8 + DOWN * 1.9)
        with self.voz("Test size cero coma dos es el veinte por ciento. Random state fija cómo se baraja, para que siempre salga igual y se pueda repetir el experimento. Y stratify mantiene la misma proporción de síes y noes en los dos montones."):
            self.play(FadeIn(cs))
        self.limpiar()

        # data leakage
        exam = E("📝", 90).shift(LEFT * 4.5 + UP * 1)
        ojo = E("👀", 70).next_to(exam, RIGHT, buff=0.4)
        with self.voz("Y cuidado con una trampa que se llama data leakage, fuga de información. Es como si, mientras estudias, alguien te dejara ver las preguntas del examen. Sacarías un diez, pero no habrías aprendido de verdad."):
            self.play(FadeIn(exam), FadeIn(ojo, shift=LEFT * 0.3))
        cl = codigo(["scaler = StandardScaler()", "X_train = scaler.fit_transform(X_train)", "X_test  = scaler.transform(X_test)"], 22, maxw=7.5).shift(RIGHT * 1.9 + UP * 1)
        with self.voz("Con el escalado pasa esto: el escalador tiene que aprender el mínimo, el máximo o la media solo con los datos de train. Por eso, fit transform, aprender y transformar, solo en train."):
            self.play(FadeIn(cl))
            m = marca(cl[1][1])
            self.play(Create(m))
        with self.voz("Y en test, solo transform: aplicar lo aprendido, sin mirar. Si haces fit con todos los datos juntos, el modelo ya ha espiado el examen."):
            self.play(Transform(m, marca(cl[1][2], VERDE)))
        regla = T("Primero separar, luego escalar. Nunca fit con test.", 30, color=ROJO, weight=BOLD).shift(DOWN * 1.5)
        self.play(Write(regla))
        self.wait(0.5)
        self.limpiar()
        f1 = self.ficha("X e y", "X: las pistas (características). y: la respuesta que el modelo tiene que aprender a adivinar.", "🎯", AZUL).shift(UP * 1.6)
        f2 = self.ficha("One-hot", "Convertir una categoría en varias columnas de 0 y 1, una por cada opción.", "💡", AMARILLO).shift(DOWN * 1.4)
        with self.voz("Fichas. X e y: las pistas y la respuesta."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("One-hot: una columna de unos y ceros por cada categoría."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        f1 = self.ficha("Escalar", "Poner todas las columnas en una escala parecida. MinMaxScaler: de 0 a 1. StandardScaler: media 0.", "📏", VERDE).shift(UP * 1.6)
        f2 = self.ficha("Data leakage", "Que el modelo vea, sin querer, información del examen (test). Da notas falsamente buenas.", "🚰", ROJO).shift(DOWN * 1.4)
        with self.voz("Escalar: poner todas las columnas en una escala parecida."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Y data leakage: que el modelo vea información del examen sin querer. Da notas falsamente buenas."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()

        # ---------------- 8. STACK ----------------
        s = self.seccion(8, "El stack tecnológico por capas")
        self.decir("Y para acabar, el proyecto final del RA1. Ahí no hay que programar, sino diseñar. Os dan un caso real, por parejas, y tenéis que elegir toda la tecnología. Eso se llama el stack tecnológico.")
        capas = [
            ("📥", "Ingesta", "cómo entran los datos (ficheros, APIs, sensores)", AZUL),
            ("🗄️", "Almacenamiento", "dónde se guardan: SQL, NoSQL, data lake", MORADO),
            ("⚙️", "Procesamiento", "limpiar y transformar: pandas o Spark", NARANJA),
            ("🧠", "Modelado", "el modelo: scikit-learn, TensorFlow, PyTorch", ROJO),
            ("🚀", "Despliegue", "ponerlo a funcionar: API, Docker, nube", VERDE),
            ("📊", "Visualización", "que la gente lo vea: Power BI, Streamlit", AMARILLO),
        ]
        pisos = VGroup()
        for em, nom, desc, col in capas:
            r = RoundedRectangle(corner_radius=0.12, width=11.5, height=0.72, fill_color=col, fill_opacity=0.22, stroke_color=col, stroke_width=3)
            contenido = VGroup(E(em, 40), T(nom, 26, color=col, weight=BOLD), T(desc, 22)).arrange(RIGHT, buff=0.3)
            contenido[2].next_to(r.get_left(), RIGHT, buff=3.6)
            contenido[0].next_to(r.get_left(), RIGHT, buff=0.25)
            contenido[1].next_to(contenido[0], RIGHT, buff=0.25)
            pisos.add(VGroup(r, contenido))
        pisos.arrange(UP, buff=0.12).move_to(UP * 0.45)
        with self.voz("Stack significa pila. Es como un edificio: cada piso es una capa, y cada capa necesita sus herramientas. Vamos a construirlo de abajo arriba, siguiendo el camino de los datos."):
            self.play(FadeIn(pisos[0], shift=UP * 0.5))
        frases = [
            "Encima, el almacenamiento: dónde se guardan los datos. En una base de datos SQL, con tablas ordenadas, en una NoSQL, más flexible, o en un data lake, un lago donde se echa todo en bruto.",
            "Luego el procesamiento: limpiar y transformar, lo que hemos hecho en este vídeo. Con pandas si caben en un ordenador, o con Spark si son tantos que hay que repartirlos entre muchos ordenadores.",
            "El modelado: scikit-learn para machine learning clásico, y TensorFlow o PyTorch para redes neuronales.",
            "El despliegue: ponerlo a funcionar de verdad. Normalmente como una API, hecha con FastAPI o Flask, metida en un contenedor Docker, y ejecutándose en la nube, en local o en el propio dispositivo.",
            "Y arriba del todo, la visualización: que las personas vean los resultados, con paneles como Power BI o con una web hecha en Streamlit.",
        ]
        for p_, fr in zip(pisos[1:], frases):
            with self.voz(fr):
                self.play(FadeIn(p_, shift=DOWN * 0.5))
        self.limpiar()
        f1 = self.ficha("API", "Una ventanilla: otros programas le mandan una pregunta y reciben la respuesta del modelo.", "🪟", VERDE).shift(UP * 1.6)
        f2 = self.ficha("Docker (contenedor)", "Una caja que lleva tu programa con todo lo que necesita, para que funcione igual en cualquier ordenador.", "📦", AZUL).shift(DOWN * 1.4)
        with self.voz("Dos fichas. API: una ventanilla. Otros programas le hacen una pregunta, y el modelo les devuelve la respuesta."):
            self.play(FadeIn(f1, shift=UP))
        with self.voz("Docker: una caja, como un contenedor de barco, que lleva tu programa con todo lo que necesita, para que funcione igual en cualquier ordenador."):
            self.play(FadeIn(f2, shift=UP))
        self.limpiar()
        lugares = VGroup(
            VGroup(E("💻", 70), T("Local", 28, color=AZUL, weight=BOLD), T("en tu ordenador", 22, color=GRIS)).arrange(DOWN, buff=0.15),
            VGroup(E("☁️", 70), T("Cloud (nube)", 28, color=MORADO, weight=BOLD), T("en servidores de otros", 22, color=GRIS)).arrange(DOWN, buff=0.15),
            VGroup(E("📱", 70), T("Edge", 28, color=VERDE, weight=BOLD), T("en el propio aparato", 22, color=GRIS)).arrange(DOWN, buff=0.15),
            VGroup(E("🔀", 70), T("Híbrido", 28, color=NARANJA, weight=BOLD), T("una mezcla", 22, color=GRIS)).arrange(DOWN, buff=0.15),
        ).arrange(RIGHT, buff=0.9).shift(UP * 0.6)
        with self.voz("También hay que decidir dónde se ejecuta. En local, en tu propio ordenador. En la nube, en servidores de empresas como Google o Amazon. En edge, que significa borde: dentro del propio aparato, como un móvil o una cámara. O una mezcla, híbrido."):
            self.play(LaggedStart(*[FadeIn(l_, shift=UP * 0.3) for l_ in lugares], lag_ratio=0.4), run_time=3.5)
        caso = T("Ej.: cámara que detecta piezas rotas en milisegundos y sin Internet → edge", 24, color=AMARILLO).shift(DOWN * 1.7)
        if caso.width > 12.8:
            caso.scale_to_fit_width(12.8)
        with self.voz("Por ejemplo, en el caso de la cámara que detecta piezas defectuosas en una fábrica, tiene que responder en milisegundos y funcionar aunque se caiga Internet. Así que el modelo tiene que ir en edge, en la propia máquina."):
            self.play(FadeIn(caso), Indicate(lugares[2], color=VERDE))
        self.limpiar()
        ent = self.lista([("👥", "Por parejas, con un caso asignado (de 8)"),
                          ("📋", "Analizar requisitos: qué entra, qué sale, restricciones"),
                          ("🥇", "Propuesta principal: lenguaje, librerías, datos, dónde se ejecuta"),
                          ("🥈", "Alternativa con otro lenguaje o framework + tabla comparativa"),
                          ("🗺️", "Diagrama de la solución y decisión final"),
                          ("🎤", "PDF de 5 a 7 páginas y defensa oral de 5 minutos")], size=26, buff=0.3).move_to(UP * 0.5)
        if ent.width > 12.8:
            ent.scale_to_fit_width(12.8)
        with self.voz("Lo que os piden: por parejas, con uno de ocho casos. Analizar los requisitos. Hacer una propuesta principal, con lenguaje, librerías, formato de datos y dónde se ejecuta."):
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in ent[:3]], lag_ratio=0.4), run_time=2.5)
        with self.voz("Luego una alternativa con otro lenguaje o framework, una tabla que las compare, un diagrama, y la decisión final. Todo en un PDF de cinco a siete páginas, y una defensa oral de cinco minutos."):
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in ent[3:]], lag_ratio=0.4), run_time=2.5)
        self.limpiar()
        clave = VGroup(E("⚖️", 100), T("No hay un stack «mejor».", 36, color=AMARILLO, weight=BOLD),
                       T("Hay uno que encaja con los requisitos del caso, y sabes explicar por qué.", 28)).arrange(DOWN, buff=0.4).shift(UP * 0.5)
        with self.voz("Y la idea clave del proyecto: no existe un stack que sea el mejor para todo. Lo que se valora es que tu elección encaje con los requisitos del caso, coste, velocidad, volumen de datos, equipo, y que sepas explicar por qué. Una propuesta sencilla bien argumentada saca más nota que una complicadísima sin justificar."):
            self.play(FadeIn(clave[0], scale=0.6))
            self.play(Write(clave[1]))
            self.play(FadeIn(clave[2], shift=UP * 0.2))
        self.limpiar()

        # ---------------- RESUMEN ----------------
        tit, filas = self.resumen([
            "Dataset = tabla: filas son ejemplos, columnas son características",
            "pandas: read_csv carga; head, info, describe y value_counts miran",
            "Limpiar: nulos (fillna/dropna), duplicados, tipos, texto (strip/lower), outliers",
            "Filtrar df[condición] · groupby agrupa · merge une tablas",
            "Gráficos: el histograma enseña los outliers; barras para comparar",
            "Automatizar: funciones + bucle sobre ficheros + try/except",
            "X = pistas, y = respuesta · one-hot para el texto",
            "Escalar (MinMax 0-1, Standard media 0) · train_test_split 80/20",
            "Data leakage: fit solo con train, nunca con test",
            "Stack por capas: ingesta, almacén, proceso, modelo, despliegue, visualización",
        ])
        with self.voz("Resumen. Un dataset es una tabla de filas y columnas. Con pandas la cargas y la miras con head, info, describe y value counts."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[:2]], lag_ratio=0.4))
        with self.voz("Luego la limpias: nulos, duplicados, tipos, texto y outliers. La filtras, agrupas y unes. Y la dibujas para entenderla."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[2:5]], lag_ratio=0.4))
        with self.voz("Todo eso se automatiza con funciones y bucles. Y para el modelo: separas X e y, conviertes el texto con one-hot, escalas y divides en train y test, sin espiar el examen."):
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in filas[5:9]], lag_ratio=0.4))
        with self.voz("Y en el proyecto final, eliges la tecnología capa a capa, justificando cada decisión con los requisitos."):
            self.play(FadeIn(filas[9], shift=RIGHT * 0.2))
        self.wait(1)
        self.limpiar()
        fin = VGroup(E("🐼", 120), T("¡Ya sabes preparar datos con Python!", 40, weight=BOLD)).arrange(DOWN, buff=0.5)
        with self.voz("Y ya está, Pau. Ahora ya sabes qué pasa con los datos desde que llegan en un fichero hasta que un modelo puede aprender de ellos. Prueba a limpiar un CSV tú mismo en Colab. ¡Ánimo!"):
            self.play(FadeIn(fin, scale=0.8))
        self.wait(1.5)
