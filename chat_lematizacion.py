import streamlit as st
import spacy
import pandas as pd

# Cargar el modelo de spaCy
pln = spacy.load("es_core_news_sm")

# Función de lematización con POS
def lematizar_con_pos(oracion):
    mensaje = pln(oracion)
    lematizacion_detallada = []
    for token in mensaje:
        lematizacion_detallada.append((token.text, token.lemma_, token.pos_))
    return lematizacion_detallada

# ==============================
# FRONTEND CON STREAMLIT
# ==============================
st.title("Chat con Lematizador")

# Estado para saber si ya saludó
if "saludo" not in st.session_state:
    st.session_state.saludo = False

entrada = st.text_input("Escribe tu mensaje (o 'salir' para terminar):")

if entrada:
    if entrada.lower() == "salir":
        st.write("Chat: Adios")
    
    elif entrada.lower() == "hola":
        st.session_state.saludo = True
        st.write("Chat: ¿Cómo estás? Envíame la oración que quieres lematizar.")
    
    elif not st.session_state.saludo:
        st.write("Chat: ¡Salúdame primero!")
    
    else:
        resultado = lematizar_con_pos(entrada)
        st.write("Chat: Tu oración lematizada con POS es:")
        df = pd.DataFrame(resultado, columns=["Token", "Lema", "POS"])
        st.table(df)  # Muestra tabla bonita con las tuplas
        st.write("Ingresa otra oración")
