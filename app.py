
import streamlit as st
import pandas as pd
import numpy as np

# Configuración de página con los colores de Axentrix
st.set_page_config(page_title="Axentrix SportTech", layout="wide")

# Estilo CSS para colores Azul Marino y Dorado
st.markdown("""
    <style>
    .main { background-color: #002366; color: white; }
    .stMetric { background-color: #1a3a8a; padding: 15px; border-radius: 10px; border: 2px solid #D4AF37; }
    h1, h2, h3 { color: #D4AF37 !important; }
    </style>
    """, unsafe_allow_html=True)

st.title("🛡️ Axentrix v1.0 - Panel de Optimización MuroFC")
st.sidebar.image("https://via.placeholder.com/150x150.png?text=AXENTRIX", width=100)
st.sidebar.title("Navegación")
menu = st.sidebar.radio("Ir a:", ["Dashboard General", "Ficha del Capitán", "Sistema Táctico 3-2", "Disciplina"])

# Mock Data (Simulando el Excel)
data = {
    'Jugador': ['Capitán', 'Fichaje 1', 'Fichaje 2', 'Fichaje 3', 'Fichaje 4', 'Fichaje 5', 'Fiel 1', 'Fiel 2'],
    'Duelos %': [92, 85, 78, 88, 82, 75, 80, 81],
    'Fatiga': [3, 5, 4, 2, 6, 4, 3, 5],
    'Posición': ['Líbero', 'Carrilero', 'Delantero', 'Central', 'Carrilero', 'Extremo', 'Pivote', 'Pivote']
}
df = pd.DataFrame(data)

if menu == "Dashboard General":
    st.header("Estado de la Plantilla")
    col1, col2, col3 = st.columns(3)
    col1.metric("Solidez del Muro", "88%", "+2%")
    col2.metric("Disponibilidad", "8/8", "100%")
    col3.metric("Fichas Activas", "5", "Nuevos")
    
    st.subheader("Rendimiento por Jugador")
    st.bar_chart(df.set_index('Jugador')['Duelos %'])

elif menu == "Ficha del Capitán":
    st.header("Análisis de Líder: Capitán")
    c1, c2 = st.columns(2)
    with c1:
        st.image("https://via.placeholder.com/200.png?text=Capitan", caption="Central Líbero")
    with c2:
        st.write("**Nombre:** [Nombre del Capitán]")
        st.write("**Estatus:** Intocable")
        st.write("**Métrica Clave:** 92% de efectividad en cobertura.")
        st.progress(92)

elif menu == "Sistema Táctico 3-2":
    st.header("Visualización del Muro (3-2)")
    st.info("Distribución espacial optimizada para control central.")
    # Dibujo táctico simple
    st.code("""
          [ POR ]
    [CEN]  [LÍBERO]  [CEN]
    [CAR]           [CAR]
        [PIV]  [PIV]
    """)

elif menu == "Disciplina":
    st.header("Control de Vestuario")
    st.table(pd.DataFrame({
        'Jugador': ['Fichaje 2', 'Fichaje 5'],
        'Incidencia': ['Retraso +5min', 'Falta material'],
        'Multa': ['2€', '5€']
    }))

st.sidebar.info("Axentrix CEO Mode: ON")
