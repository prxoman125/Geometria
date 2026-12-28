import matplotlib.patches as patches
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Cancha en Vista Superior", layout="centered")

# Ocultar barra superior y enlace de GitHub + barra lateral al 30% + sliders blancos + subir contenido
st.markdown(
    """
    <style>
    header[data-testid="stHeader"],
    #MainMenu,
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    .stDeployButton,
    a[href*="github.com"] {
        display: none !important;
        visibility: hidden !important;
    }

    /* Barra lateral izquierda al 30% del ancho de la pantalla */
    section[data-testid="stSidebar"] {
        width: 30vw !important;
        min-width: 30vw !important;
        max-width: 30vw !important;
    }

    /* Subir el contenedor principal acercándolo al borde superior */
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 1rem !important;
    }

    h1 {
        margin-top: -0.6rem !important;
        margin-bottom: 0.4rem !important;
    }

    [data-testid="stSlider"] [data-baseweb="slider"] > div > div {
        background-color: #ffffff !important;
    }
    [data-testid="stSlider"] div[role="slider"] {
        background-color: #ffffff !important;
        border-color: #ffffff !important;
    }
    [data-testid="stSlider"] [data-testid="stThumbValue"],
    [data-testid="stSlider"] [data-testid="stTickBarMin"],
    [data-testid="stSlider"] [data-testid="stTickBarMax"] {
        color: #ffffff !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Vista Superior de Cancha Interactiva")

# Controles en la barra lateral
st.sidebar.header("Ajustar Dimensiones (metros)")
largo = st.sidebar.slider("Largo de la cancha (m)", min_value=20, max_value=120, value=105)
ancho = st.sidebar.slider("Ancho de la cancha (m)", min_value=15, max_value=90, value=68)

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

# Valores fijos e incambiables de transparencia
opacidad_lineas = 1.0
opacidad_relleno = 0.0

color_blanco = (1.0, 1.0, 1.0, opacidad_lineas)
color_relleno = (1.0, 1.0, 1.0, opacidad_relleno)

# Figura y ejes sin fondo (transparentes)
fig, ax = plt.subplots(figsize=(8, 6))
fig.patch.set_alpha(0.0)
fig.patch.set_facecolor("none")
ax.patch.set_alpha(0.0)
ax.set_facecolor("none")

# Líneas exteriores de la cancha
cancha = patches.Rectangle((0, 0), largo, ancho, linewidth=2, edgecolor=color_blanco, facecolor=color_relleno)
ax.add_patch(cancha)

# Línea central
ax.plot([largo / 2, largo / 2], [0, ancho], color=color_blanco, linewidth=2)

# Círculo central
radio_central = min(largo, ancho) * 0.13
circulo_central = patches.Circle((largo / 2, ancho / 2), radio_central, linewidth=2, edgecolor=color_blanco, facecolor="none")
ax.add_patch(circulo_central)
ax.plot(largo / 2, ancho / 2, marker="o", color=color_blanco, markersize=4)

# Áreas grandes
area_largo = largo * 0.15
area_ancho = ancho * 0.55
area_y = (ancho - area_ancho) / 2

area_izq = patches.Rectangle((0, area_y), area_largo, area_ancho, linewidth=2, edgecolor=color_blanco, facecolor="none")
area_der = patches.Rectangle((largo - area_largo, area_y), area_largo, area_ancho, linewidth=2, edgecolor=color_blanco, facecolor="none")
ax.add_patch(area_izq)
ax.add_patch(area_der)

# Áreas chicas
chica_largo = largo * 0.05
chica_ancho = min(ancho * 0.85, max(ancho * 0.25, ancho_porteria + ancho * 0.12))
chica_y = (ancho - chica_ancho) / 2

chica_izq = patches.Rectangle((0, chica_y), chica_largo, chica_ancho, linewidth=2, edgecolor=color_blanco, facecolor="none")
chica_der = patches.Rectangle((largo - chica_largo, chica_y), chica_largo, chica_ancho, linewidth=2, edgecolor=color_blanco, facecolor="none")
ax.add_patch(chica_izq)
ax.add_patch(chica_der)

# Porterías translúcidas
porteria_y = (ancho - ancho_porteria) / 2

porteria_izq = patches.Rectangle(
    (-profundidad_porteria, porteria_y),
    profundidad_porteria,
    ancho_porteria,
    linewidth=2.2,
    edgecolor=color_blanco,
    facecolor=color_relleno,
)
porteria_der = patches.Rectangle(
    (largo, porteria_y),
    profundidad_porteria,
    ancho_porteria,
    linewidth=2.2,
    edgecolor=color_blanco,
    facecolor=color_relleno,
)
ax.add_patch(porteria_izq)
ax.add_patch(porteria_der)

# Ajustes de ejes y proporción real con texto en blanco
margen_x = max(largo, ancho) * 0.08 + profundidad_porteria
margen_y = max(largo, ancho) * 0.08
ax.set_xlim(-margen_x, largo + margen_x)
ax.set_ylim(-margen_y, ancho + margen_y)
ax.set_aspect("equal")
ax.set_xlabel("Largo (m)", color=color_blanco)
ax.set_ylabel("Ancho (m)", color=color_blanco)
ax.set_title(f"Cancha: {largo}m x {ancho}m | Portería: {ancho_porteria:.1f}m", color=color_blanco, pad=6)
ax.tick_params(colors=color_blanco)

for spine in ax.spines.values():
    spine.set_visible(False)

# Recortar espacio superior e inferior extra dentro de la figura
fig.subplots_adjust(top=0.92, bottom=0.12)

st.pyplot(fig, transparent=True)
