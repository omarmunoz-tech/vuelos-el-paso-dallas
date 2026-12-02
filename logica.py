# logica.py: los cálculos y los textos de la app.
# La app muestra lo que se guarda en las variables de este archivo.
# Solo ciclos, condicionales, listas y funciones.

from datos import cargar


# ==============================================================
# BASE DE DATOS
# ==============================================================

ARCHIVO = "vuelos_el_paso.csv"

filas = cargar(ARCHIVO)

# Las tres preguntas usan los vuelos que salen de El Paso a cualquiera de los dos
# aeropuertos de Dallas. De los 32739 vuelos del archivo, quedan 4356.
vuelos_dallas = []
for vuelo in filas:
    if vuelo["tipo"] == "Salida":
        if vuelo["destino"] == "Dallas (DAL)" or vuelo["destino"] == "Dallas/Fort Worth (DFW)":
            vuelos_dallas.append(vuelo)


# ==============================================================
# LA APP
# ==============================================================

nombre_app = "Vuelos de El Paso a Dallas"
descripcion_app = "Qué vuelo reservar para llegar a tiempo a una junta en Dallas."

persona = "Mariana, ingeniera de procesos"
quien_es = "Trabaja en una maquiladora de Juárez y vuela seguido de El Paso a Dallas para juntas en el corporativo. Si el vuelo llega tarde, se pierde la junta."
decision = "Qué vuelo reservar para llegar a tiempo a la junta."


# ==============================================================
# PREGUNTA 1
# ==============================================================

pregunta_1 = "¿Con qué aerolínea es más probable llegar a tiempo?"

# ---------- Funciones auxiliares ----------

def porcentaje_a_tiempo(vuelos):
    # Porcentaje de vuelos que llegaron a tiempo: con menos de 15 minutos de retraso.
    # Un vuelo cancelado o desviado no llegó a tiempo.
    # Ejemplo: porcentaje_a_tiempo(vuelos_dallas) regresa 77.4
    a_tiempo = 0
    for vuelo in vuelos:
        if vuelo["cancelado"] == "No" and vuelo["desviado"] == "No":
            if vuelo["retraso_llegada_min"] < 15:
                a_tiempo = a_tiempo + 1
    return round(a_tiempo / len(vuelos) * 100, 1)


def vuelos_de_aerolinea(vuelos, aerolinea):
    # Los vuelos de una aerolínea.
    # Ejemplo: len(vuelos_de_aerolinea(vuelos_dallas, "Frontier")) regresa 39
    vuelos_de_la_aerolinea = []
    for vuelo in vuelos:
        if vuelo["aerolinea"] == aerolinea:
            vuelos_de_la_aerolinea.append(vuelo)
    return vuelos_de_la_aerolinea


def porcentaje_de_aerolinea(vuelos, aerolinea):
    # Porcentaje a tiempo de los vuelos de una aerolínea.
    # Ejemplos: porcentaje_de_aerolinea(vuelos_dallas, "Southwest") regresa 79.1
    #           porcentaje_de_aerolinea(vuelos_dallas, "American") regresa 76.3
    vuelos_de_la_aerolinea = vuelos_de_aerolinea(vuelos, aerolinea)
    return porcentaje_a_tiempo(vuelos_de_la_aerolinea)

# ---------- Respuesta ----------
# La aerolínea con el porcentaje a tiempo más alto.
# Frontier se deja fuera: solo tiene 39 vuelos a Dallas, muy pocos para
# compararla con American (2554) y Southwest (1763).
def calcular_respuesta_1():
    aerolineas = ["American", "Southwest"]
    mejor = aerolineas[0]
    mayor = porcentaje_de_aerolinea(vuelos_dallas, mejor)
    for aerolinea in aerolineas:
        porcentaje = porcentaje_de_aerolinea(vuelos_dallas, aerolinea)
        if porcentaje > mayor:
            mayor = porcentaje
            mejor = aerolinea
    return mejor

respuesta_1 = calcular_respuesta_1()

# ---------- Gráfica (opcional, puntos extra) ----------
titulo_grafica_1 = "Porcentaje de vuelos de ELP a Dallas que llegan a tiempo, por aerolínea"

opciones_grafica_1 = ["American", "Southwest"]

def calcular_valores_grafica_1(opciones):
    valores = []
    for opcion in opciones:
        valor = porcentaje_de_aerolinea(vuelos_dallas, opcion)
        valores.append(valor)
    return valores

valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

# ---------- Cómo se calculó ----------
pasos_1 = [
    "Se separaron los vuelos que salen de El Paso a Dallas (DAL o DFW).",
    "Se dejó fuera a Frontier porque tiene muy pocos vuelos a Dallas para compararla con American y Southwest.",
    "Un vuelo llegó a tiempo si su retraso fue de menos de 15 minutos. Si se canceló o se desvió, no llegó a tiempo.",
    "Para cada aerolínea se sacó el porcentaje de sus vuelos que llegaron a tiempo.",
    "Se eligió la aerolínea con el porcentaje más alto.",
]


# ==============================================================
# PREGUNTA 2
# ==============================================================

pregunta_2 = "¿Conviene más volar en la mañana o en la tarde?"

# ---------- Funciones auxiliares ----------

def vuelos_de_horario(vuelos, horario):
    # Los vuelos de un horario: "Mañana" si salen antes de las 12,
    # "Tarde" si salen a las 12 o después.
    vuelos_del_horario = []
    for vuelo in vuelos:
        if horario == "Mañana" and vuelo["hora_salida"] < 12:
            vuelos_del_horario.append(vuelo)
        elif horario == "Tarde" and vuelo["hora_salida"] >= 12:
            vuelos_del_horario.append(vuelo)
    return vuelos_del_horario


def porcentaje_de_horario(vuelos, horario):
    # Porcentaje a tiempo de los vuelos de un horario.
    # Usa porcentaje_a_tiempo, la misma función de la pregunta 1.
    # Ejemplos: porcentaje_de_horario(vuelos_dallas, "Mañana") regresa 85.2
    #           porcentaje_de_horario(vuelos_dallas, "Tarde") regresa 68.6
    vuelos_del_horario = vuelos_de_horario(vuelos, horario)
    return porcentaje_a_tiempo(vuelos_del_horario)

# ---------- Respuesta ----------
# El horario con el porcentaje a tiempo más alto.
def calcular_respuesta_2():
    horarios = ["Mañana", "Tarde"]
    mejor = horarios[0]
    mayor = porcentaje_de_horario(vuelos_dallas, mejor)
    for horario in horarios:
        porcentaje = porcentaje_de_horario(vuelos_dallas, horario)
        if porcentaje > mayor:
            mayor = porcentaje
            mejor = horario
    return mejor

respuesta_2 = calcular_respuesta_2()

# ---------- Gráfica (opcional, puntos extra) ----------
titulo_grafica_2 = "Porcentaje de vuelos de ELP a Dallas que llegan a tiempo, por horario de salida"

opciones_grafica_2 = ["Mañana", "Tarde"]

def calcular_valores_grafica_2(opciones):
    valores = []
    for opcion in opciones:
        valor = porcentaje_de_horario(vuelos_dallas, opcion)
        valores.append(valor)
    return valores

valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

# ---------- Cómo se calculó ----------
pasos_2 = [
    "Los vuelos a Dallas se dividieron en los que salen antes de las 12:00 (mañana) y los que salen a las 12:00 o después (tarde).",
    "En cada horario se sacó el porcentaje de vuelos que llegaron a tiempo, con la misma regla de la pregunta 1.",
    "Se eligió el horario con el porcentaje más alto.",
]


# ==============================================================
# PREGUNTA 3
# ==============================================================

pregunta_3 = "¿Con cuánta anticipación debe llegar el vuelo?"

# ---------- Funciones auxiliares ----------
# El margen es el tiempo, en minutos, entre la hora programada de llegada del vuelo
# y la hora a la que Mariana necesita salir del aeropuerto hacia la junta.
# El margen sirve para los retrasos, no para las cancelaciones: se calcula con los
# vuelos que sí llegaron.

def vuelos_que_llegaron(vuelos):
    # Los vuelos que no se cancelaron ni se desviaron.
    # Ejemplo: len(vuelos_que_llegaron(vuelos_dallas)) regresa 4253
    llegaron = []
    for vuelo in vuelos:
        if vuelo["cancelado"] == "No" and vuelo["desviado"] == "No":
            llegaron.append(vuelo)
    return llegaron


def porcentaje_dentro_del_margen(vuelos, margen):
    # Porcentaje de vuelos que llegaron con un retraso igual o menor que el margen.
    # Ejemplos: porcentaje_dentro_del_margen(vuelos_que_llegaron(vuelos_dallas), 30) regresa 86.3
    #           porcentaje_dentro_del_margen(vuelos_que_llegaron(vuelos_dallas), 60) regresa 92.4
    dentro = 0
    for vuelo in vuelos:
        if vuelo["retraso_llegada_min"] <= margen:
            dentro = dentro + 1
    return round(dentro / len(vuelos) * 100, 1)


def texto_de_margen(minutos):
    # Cómo se escribe un margen en la app.
    # Ejemplo: texto_de_margen(90) regresa "1 hora y media"
    if minutos == 30:
        return "30 minutos"
    elif minutos == 60:
        return "1 hora"
    elif minutos == 90:
        return "1 hora y media"
    else:
        return "2 horas"

# ---------- Respuesta ----------
# El margen más corto con el que al menos 9 de cada 10 vuelos llegan dentro del margen.
# Primero se guardan en una lista los márgenes que llegan a 90%. Los márgenes van
# de menor a mayor, así que el primero de esa lista es el más corto.
# 30: 86.3, 60: 92.4, 90: 94.9, 120: 96.5. La lista queda [60, 90, 120]: se queda con 60.
def calcular_respuesta_3():
    margenes = [30, 60, 90, 120]
    llegaron = vuelos_que_llegaron(vuelos_dallas)
    margenes_suficientes = []
    for margen in margenes:
        if porcentaje_dentro_del_margen(llegaron, margen) >= 90:
            margenes_suficientes.append(margen)
    return texto_de_margen(margenes_suficientes[0])

respuesta_3 = calcular_respuesta_3()

# ---------- Gráfica (opcional, puntos extra) ----------
titulo_grafica_3 = "Porcentaje de vuelos de ELP a Dallas que llegan dentro del margen, sin contar cancelados ni desviados"

opciones_grafica_3 = [30, 60, 90, 120]

def calcular_valores_grafica_3(opciones):
    llegaron = vuelos_que_llegaron(vuelos_dallas)
    valores = []
    for opcion in opciones:
        valor = porcentaje_dentro_del_margen(llegaron, opcion)
        valores.append(valor)
    return valores

valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)

# ---------- Cómo se calculó ----------
pasos_3 = [
    "De los vuelos a Dallas se dejaron fuera los cancelados y los desviados, porque para ellos no sirve ningún margen.",
    "El margen es el tiempo entre la hora programada de llegada del vuelo y la hora a la que Mariana tiene que salir del aeropuerto hacia la junta.",
    "Para 30 minutos, 1 hora, 1 hora y media y 2 horas se sacó el porcentaje de vuelos que llegaron con un retraso igual o menor que el margen.",
    "Se eligió el margen más corto con el que al menos 9 de cada 10 vuelos llegan dentro del margen.",
]
