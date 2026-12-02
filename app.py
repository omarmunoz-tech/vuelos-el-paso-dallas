# app.py: la pantalla de la app.
# Los resultados vienen de logica.py; las tarjetas y gráficas de esta app están en diseno.py.

import streamlit as st

# Ejecutar este archivo en Thonny (F5) abre la app en el navegador
if not st.runtime.exists():
    import sys
    from streamlit.web import cli
    sys.argv = ["streamlit", "run", __file__, "--server.runOnSave", "true", "--server.showEmailPrompt", "false"]
    sys.exit(cli.main())

import os
import logica
import diseno

# Carpeta de la app, para encontrar las imágenes
CARPETA = os.path.dirname(__file__)

st.set_page_config(page_title=logica.nombre_app, page_icon="✈️", layout="wide")
diseno.estilos()


def inicio():
    st.image(os.path.join(CARPETA, "portada.png"), width="stretch")
    st.title(logica.nombre_app)
    st.markdown(f"*{logica.descripcion_app}*")
    st.divider()

    columna_1, columna_2, columna_3 = st.columns(3, gap="large")
    with columna_1:
        st.caption("AEROLÍNEA")
        st.markdown(f"## :primary[{logica.respuesta_1}]")
        st.page_link(pagina_1, label="Ver la comparación", icon=":material/arrow_forward:")
    with columna_2:
        st.caption("HORARIO")
        st.markdown(f"## :primary[{logica.respuesta_2}]")
        st.page_link(pagina_2, label="Ver la comparación", icon=":material/arrow_forward:")
    with columna_3:
        st.caption("MARGEN")
        st.markdown(f"## :primary[{logica.respuesta_3}]")
        st.page_link(pagina_3, label="Ver la comparación", icon=":material/arrow_forward:")

    st.divider()
    st.caption(f"Se analizaron los {len(logica.vuelos_dallas):,} vuelos que salieron de El Paso (ELP) a Dallas Love Field (DAL) "
               "y Dallas/Fort Worth (DFW) entre septiembre de 2025 y agosto de 2026. Datos: Bureau of Transportation Statistics.")


def pregunta_1():
    diseno.encabezado("Pregunta 1 · Aerolínea", logica.pregunta_1, logica.respuesta_1)

    diseno.grafica_de_barras(logica.titulo_grafica_1, logica.opciones_grafica_1, logica.valores_grafica_1, logica.respuesta_1)

    diseno.como_se_calculo(logica.pasos_1)


def pregunta_2():
    diseno.encabezado("Pregunta 2 · Horario", logica.pregunta_2, logica.respuesta_2)

    diseno.grafica_de_barras(logica.titulo_grafica_2, logica.opciones_grafica_2, logica.valores_grafica_2, logica.respuesta_2)

    diseno.como_se_calculo(logica.pasos_2)


def pregunta_3():
    diseno.encabezado("Pregunta 3 · Margen", logica.pregunta_3, logica.respuesta_3)

    nombres = []
    for opcion in logica.opciones_grafica_3:
        nombres.append(logica.texto_de_margen(opcion))
    diseno.grafica_de_barras(logica.titulo_grafica_3, nombres, logica.valores_grafica_3, logica.respuesta_3, en_orden_de_la_lista=True)

    diseno.como_se_calculo(logica.pasos_3)


pagina_inicio = st.Page(inicio, title="Inicio", icon=":material/home:", default=True)
pagina_1 = st.Page(pregunta_1, title="Aerolínea", icon=":material/flight:")
pagina_2 = st.Page(pregunta_2, title="Horario", icon=":material/schedule:")
pagina_3 = st.Page(pregunta_3, title="Margen", icon=":material/timer:")
pagina = st.navigation([pagina_inicio, pagina_1, pagina_2, pagina_3])

# logica.persona es "Nombre, rol": el nombre y el rol van en líneas distintas en la tarjeta
nombre, rol = logica.persona.split(", ", 1)

st.logo(os.path.join(CARPETA, "logo.png"), size="large")
with st.sidebar:
    diseno.persona(nombre, rol.capitalize(), logica.quien_es, logica.decision)

pagina.run()
