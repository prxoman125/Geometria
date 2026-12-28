import matplotlib.patches as patches
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Cancha en Vista Superior", layout="centered")
st.title("Vista Superior de Cancha Interactiva")

# Controles en la barra lateral
st.sidebar.header("Ajustar Dimensiones (metros)")
largo = st.sidebar.slider("Largo de la cancha (m)", min_value=20, max_value=120, value=105)
ancho = st.sidebar.slider("Ancho de la cancha (m)", min_value=15, max_value=90, value=68)

# Configuración de la figura
fig, ax = plt.subplots(figsize=(8, 6))
ax.set_facecolor("#2e7d32")  # Color verde césped

# Líneas exteriores de la cancha
cancha = patches.Rectangle((0, 0), largo, ancho, linewidth=2, edgecolor="white", facecolor="none")
ax.add_patch(cancha)

# Línea central
ax.plot([largo / 2, largo / 2], [0, ancho], color="white", linewidth=2)

# Círculo central (escalado proporcionalmente)
radio_central = min(largo, ancho) * 0.13
circulo_central = patches.Circle((largo / 2, ancho / 2), radio_central, linewidth=2, edgecolor="white", facecolor="none")
ax.add_patch(circulo_central)
ax.plot(largo / 2, ancho / 2, "wo", markersize=4)  # Punto central

# Áreas grandes (proporcionales al tamaño de la cancha)
area_largo = largo * 0.15
area_ancho = ancho * 0.55
area_y = (ancho - area_ancho) / 2

area_izq = patches.Rectangle((0, area_y), area_largo, area_ancho, linewidth=2, edgecolor="white", facecolor="none")
area_der = patches.Rectangle((largo - area_largo, area_y), area_largo, area_ancho, linewidth=2, edgecolor="white", facecolor="none")
ax.add_patch(area_izq)
ax.add_patch(area_der)

# Áreas chicas
chica_largo = largo * 0.05
chica_ancho = ancho * 0.25
chica_y = (ancho - chica_ancho) / 2

chica_izq = patches.Rectangle((0, chica_y), chica_largo, chica_ancho, linewidth=2, edgecolor="white", facecolor="none")
chica_der = patches.Rectangle((largo - chica_largo, chica_y), chica_largo, chica_ancho, linewidth=2, edgecolor="white", facecolor="none")
ax.add_patch(chica_izq)
ax.add_patch(chica_der)

# Ajustes de ejes y proporción real
margen = max(largo, ancho) * 0.08
ax.set_xlim(-margen, largo + margen)
ax.set_ylim(-margen, ancho + margen)
ax.set_aspect("equal")  # Mantiene la proporción real entre ancho y largo
ax.set_xlabel("Largo (m)")
ax.set_ylabel("Ancho (m)")
ax.set_title(f"Dimensiones: {largo}m x {ancho}m")

# Ocultar los bordes negros innecesarios
for spine in ax.spines.values():
    spine.set_visible(False)

# Mostrar el gráfico en Streamlit
st.pyplot(fig)
