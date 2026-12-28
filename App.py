import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np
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

# Dimensiones fijas e incambiables de la cancha
largo = 38
ancho = 22

# Control en la barra lateral para el ancho de la portería (base 5.0 m)
st.sidebar.header("Ajustar Portería (metros)")
max_porteria = float(max(2, ancho - 4))
ancho_porteria = st.sidebar.slider(
    "Ancho de la portería (m)",
    min_value=1.0,
    max_value=max_porteria,
    value=5.0,
    step=0.1,
)
profundidad_porteria = max(1.5, largo * 0.025)

porteria_y_min = (ancho - ancho_porteria) / 2
porteria_y_max = porteria_y_min + ancho_porteria

# Controles para Delantero Rojo, Balón y Portero Blanco (lado izquierdo)
st.sidebar.header("Posiciones")

st.sidebar.subheader("Delantero (Rojo)")
rojo_x = st.sidebar.slider("X Rojo (m)", min_value=0.0, max_value=float(largo), value=14.0, step=0.5)
rojo_y = st.sidebar.slider("Y Rojo (m)", min_value=0.0, max_value=float(ancho), value=13.0, step=0.5)

st.sidebar.subheader("Balón")
balon_x = st.sidebar.slider("X Balón (m)", min_value=0.0, max_value=float(largo), value=13.0, step=0.5)
balon_y = st.sidebar.slider("Y Balón (m)", min_value=0.0, max_value=float(ancho), value=12.5, step=0.5)

st.sidebar.subheader("Portero Contrario (Blanco)")
portero_x = st.sidebar.slider("X Portero (m)", min_value=0.0, max_value=6.0, value=1.2, step=0.2)
portero_y = st.sidebar.slider(
    "Y Portero (m)",
    min_value=round(porteria_y_min, 1),
    max_value=round(porteria_y_max, 1),
    value=round(ancho / 2, 1),
    step=0.1,
)

# --- Cálculo de la dirección de tiro más probable (hacia la portería izquierda) ---
# Evaluamos puntos a lo largo de la línea de gol izquierda (x = 0)
puntos_gol_y = np.linspace(porteria_y_min + 0.15, porteria_y_max - 0.15, 25)

# Distancia perpendicular del portero a cada posible línea de tiro desde el balón
dx_tiro = 0.0 - balon_x
mejor_y = ancho / 2
mejor_margen = -1.0

for gy in puntos_gol_y:
    dy_tiro = gy - balon_y
    longitud = np.hypot(dx_tiro, dy_tiro)
    if longitud == 0:
        continue
    # Proyección del portero sobre el segmento balón -> punto en la portería
    t = ((portero_x - balon_x) * dx_tiro + (portero_y - balon_y) * dy_tiro) / (longitud**2)
    t = np.clip(t, 0.0, 1.0)
    proj_x = balon_x + t * dx_tiro
    proj_y = balon_y + t * dy_tiro
    distancia_al_portero = np.hypot(portero_x - proj_x, portero_y - proj_y)

    # Pequeña penalización si el tiro va muy pegado al poste
    margen_poste = min(gy - porteria_y_min, porteria_y_max - gy)
    puntaje = distancia_al_portero + 0.05 * margen_poste
    if puntaje > mejor_margen:
        mejor_margen = puntaje
        mejor_y = gy

# Determinar la zona recomendada y la distancia del delantero al balón
tercio = ancho_porteria / 3
if mejor_y < porteria_y_min + tercio:
    zona_tiro = "Palo inferior (izquierdo)"
elif mejor_y > porteria_y_max - tercio:
    zona_tiro = "Palo superior (derecho)"
else:
    zona_tiro = "Centro de la portería"

distancia_delantero_balon = np.hypot(rojo_x - balon_x, rojo_y - balon_y)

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
porteria_izq = patches.Rectangle(
    (-profundidad_porteria, porteria_y_min),
    profundidad_porteria,
    ancho_porteria,
    linewidth=2.2,
    edgecolor=color_blanco,
    facecolor=color_relleno,
)
porteria_der = patches.Rectangle(
    (largo, porteria_y_min),
    profundidad_porteria,
    ancho_porteria,
    linewidth=2.2,
    edgecolor=color_blanco,
    facecolor=color_relleno,
)
ax.add_patch(porteria_izq)
ax.add_patch(porteria_der)

# Línea punteada / flecha del tiro más probable
if balon_x > 0.2:
    ax.annotate(
        "",
        xy=(0.0, mejor_y),
        xytext=(balon_x, balon_y),
        arrowprops=dict(arrowstyle="->", color="#FFD54F", lw=2, linestyle="--"),
        zorder=4,
    )

# Dibujar Delantero Rojo, Portero Blanco y Balón
ax.scatter(rojo_x, rojo_y, s=220, color="#F44336", edgecolors="white", linewidths=1.5, zorder=5)
ax.text(rojo_x, rojo_y + 1.0, f"Delantero ({rojo_x:.1f}, {rojo_y:.1f})", color="white", fontsize=8, ha="center", va="bottom", zorder=6)

ax.scatter(portero_x, portero_y, s=200, color="#FFFFFF", edgecolors="#222222", linewidths=1.5, zorder=5)
ax.text(portero_x, portero_y - 1.1, "Portero", color="white", fontsize=8, ha="center", va="top", zorder=6)

ax.scatter(balon_x, balon_y, s=90, color="#FFD54F", edgecolors="black", linewidths=1.2, zorder=6)
ax.text(balon_x, balon_y - 0.9, "Balón", color="#FFD54F", fontsize=7.5, ha="center", va="top", zorder=6)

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

fig.subplots_adjust(top=0.92, bottom=0.12)

st.pyplot(fig, transparent=True)

# Respuesta de análisis de tiro debajo de la cancha
if distancia_delantero_balon > 2.5:
    st.warning(
        f"El delantero está a **{distancia_delantero_balon:.1f} m** del balón. "
        f"Si logra rematar desde ahí, la zona más abierta es el **{zona_tiro}** (Y ≈ {mejor_y:.1f} m)."
    )
else:
    st.info(
        f"**Tiro más probable:** hacia el **{zona_tiro}** (punto Y ≈ {mejor_y:.1f} m en la portería izquierda), "
        f"ya que es el ángulo con mayor espacio libre respecto al portero."
    )
