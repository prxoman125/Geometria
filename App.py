import matplotlib.patches as patches
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Cancha en Vista Superior", layout="centered")
st.title("Vista Superior de Cancha Interactiva")

# Controles en la barra lateral
st.sidebar.header("Ajustar Dimensiones (metros)")
largo = st.sidebar.slider("Largo de la cancha (m)", min_value=20, max_value=120, value=105)
ancho = st.sidebar.slider("Ancho de la cancha (m)", min_value=15, max_value=90, value=68)

# El ancho de la portería no puede superar el ancho total de la cancha
max_porteria = max(2, ancho - 4)
porteria_valor_inicial = min(7.32, float(max_porteria))
ancho_porteria = st.sidebar.slider(
    "Ancho de la portería (m)",
    min_value=1.0,
    max_value=float(max_porteria),
    value=porteria_valor_inicial,
    step=0.1,
)
profundidad_porteria = max(1.5, largo * 0.025)

# Configuración de la figura en modo oscuro
fig, ax = plt.subplots(figsize=(8, 6))
fig.patch.set_facecolor("#0e1117")  # Fondo exterior acorde al modo oscuro
ax.set_facecolor("#000000")  # Fondo de la cancha en negro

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

# Áreas chicas (adaptadas al ancho de la portería)
chica_largo = largo * 0.05
chica_ancho = min(ancho * 0.85, max(ancho * 0.25, ancho_porteria + ancho * 0.12))
chica_y = (ancho - chica_ancho) / 2

chica_izq = patches.Rectangle((0, chica_y), chica_largo, chica_ancho, linewidth=2, edgecolor="white", facecolor="none")
chica_der = patches.Rectangle((largo - chica_largo, chica_y), chica_largo, chica_ancho, linewidth=2, edgecolor="white", facecolor="none")
ax.add_patch(chica_izq)
ax.add_patch(chica_der)

# Porterías (izquierda y derecha)
porteria_y = (ancho - ancho_porteria) / 2

porteria_izq = patches.Rectangle(
    (-profundidad_porteria, porteria_y),
    profundidad_porteria,
    ancho_porteria,
    linewidth=2.2,
    edgecolor="white",
    facecolor="#ffffff22",
)
porteria_der = patches.Rectangle(
    (largo, porteria_y),
    profundidad_porteria,
    ancho_porteria,
    linewidth=2.2,
    edgecolor="white",
    facecolor="#ffffff22",
)
ax.add_patch(porteria_izq)
ax.add_patch(porteria_der)

# Ajustes de ejes y proporción real con texto y números en blanco
margen_x = max(largo, ancho) * 0.08 + profundidad_porteria
margen_y = max(largo, ancho) * 0.08
ax.set_xlim(-margen_x, largo + margen_x)
ax.set_ylim(-margen_y, ancho + margen_y)
ax.set_aspect("equal")
ax.set_xlabel("Largo (m)", color="white")
ax.set_ylabel("Ancho (m)", color="white")
ax.set_title(f"Cancha: {largo}m x {ancho}m | Portería: {ancho_porteria:.1f}m", color="white")
ax.tick_params(colors="white")

# Ocultar los bordes negros innecesarios
for spine in ax.spines.values():
    spine.set_visible(False)

# Mostrar el gráfico en Streamlit
st.pyplot(fig)
