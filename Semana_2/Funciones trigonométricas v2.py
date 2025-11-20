import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio

# Renderizador por defecto (abre en navegador)
# pio.renderers.default = "browser"
# pio.renderers.default = "vscode"
pio.renderers.default = "notebook"

# --- Datos ---
x = np.linspace(-4*np.pi, 4*np.pi, 300)
sin_x = np.sin(x)
cos_x = np.cos(x)
tan_x = np.tan(x)
clip_limits = [1, 2, 3, 4, 5]
tan_clipped_dict = {L: np.clip(tan_x, -L, L) for L in clip_limits}
initial_L = 3

# --- Crear subplots con espacio optimizado ---
fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=("Seno de x", "Coseno de x", "Tangente de x (limitada)", "Seno y Coseno de x"),
    horizontal_spacing=0.12, vertical_spacing=0.25
)

# Subplot 1: sin(x)
fig.add_trace(go.Scatter(x=x, y=sin_x, mode="lines+markers",
                         line=dict(color="crimson", dash="solid"),
                         marker=dict(symbol="cross", size=5),
                         name="sin(x)"), row=1, col=1)
fig.update_xaxes(title_text="x", row=1, col=1)
fig.update_yaxes(title_text="sin(x)", row=1, col=1)

# Subplot 2: cos(x)
fig.add_trace(go.Scatter(x=x, y=cos_x, mode="lines",
                         line=dict(color="seagreen", dash="dash"),
                         name="cos(x)"), row=1, col=2)
fig.update_xaxes(title_text="x", row=1, col=2)
fig.update_yaxes(title_text="cos(x)", row=1, col=2)

# Subplot 3: tan(x) limitada y original
fig.add_trace(go.Scatter(x=x, y=tan_clipped_dict[initial_L], mode="lines",
                         line=dict(color="royalblue", dash="dashdot"),
                         name=f"tan(x) limitada (±{initial_L})"), row=2, col=1)
fig.add_trace(go.Scatter(x=x, y=tan_x, mode="lines",
                         line=dict(color="gray", dash="dot"),
                         name="tan(x) original", visible=False), row=2, col=1)
fig.update_xaxes(title_text="x", row=2, col=1)
fig.update_yaxes(title_text="tan(x)", row=2, col=1)

# Subplot 4: sin y cos juntos
fig.add_trace(go.Scatter(x=x, y=sin_x, mode="lines",
                         line=dict(color="magenta", dash="solid"),
                         name="sin(x)"), row=2, col=2)
fig.add_trace(go.Scatter(x=x, y=cos_x, mode="lines",
                         line=dict(color="deepskyblue", dash="dash"),
                         name="cos(x)"), row=2, col=2)
fig.update_xaxes(title_text="x", row=2, col=2)
fig.update_yaxes(title_text="Valor", row=2, col=2)

# --- Layout general ---
fig.update_layout(
    title_text="Funciones trigonométricas entre -4π y 4π",
    title_x=0.5,
    template="plotly_white",  # Tema inicial
    height=950, width=1200,
    margin=dict(l=60, r=40, t=140, b=80),
    legend=dict(orientation="h", yanchor="bottom", y=-0.18, xanchor="center", x=0.5),
    xaxis=dict(showgrid=True), xaxis2=dict(showgrid=True),
    xaxis3=dict(showgrid=True), xaxis4=dict(showgrid=True),
    yaxis=dict(showgrid=True), yaxis2=dict(showgrid=True),
    yaxis3=dict(showgrid=True), yaxis4=dict(showgrid=True)
)

# --- Botones interactivos ---
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            direction="left",
            x=0.5, y=1.22,
            xanchor="center",
            buttons=[
                dict(label="Mostrar tan(x) limitada", method="update",
                     args=[{"visible": [True, True, True, False, True, True]}, {}]),
                dict(label="Mostrar tan(x) original", method="update",
                     args=[{"visible": [True, True, False, True, True, True]}, {}]),
                dict(label="Tema oscuro", method="relayout",
                     args=[{"template": "plotly_dark"}]),
                dict(label="Tema claro", method="relayout",
                     args=[{"template": "plotly_white"}])
            ]
        )
    ],
    sliders=[dict(
        active=clip_limits.index(initial_L),
        currentvalue={"prefix": "Clip tan(x): ", "visible": True},
        pad={"t": 50},
        steps=[dict(method="restyle", label=f"±{L}",
                    args=[{"y": [tan_clipped_dict[L]]}, [2]]) for L in clip_limits],
        x=0.5, y=1.12, xanchor="center"
    )]
)

# --- Exportación opcional ---
# fig.write_html("funciones_trigonometricas_interactivas.html", include_plotlyjs="cdn")
# fig.write_image("funciones_trigonometricas_interactivas.png")  # Requiere: pip install kaleido
