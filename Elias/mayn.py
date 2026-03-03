import dash
from dash import dcc, html
import plotly.graph_objects as go 
import numpy as np 

# O caminho: N é o numero de pontos que vamos usar
n = 100
# O caminho: Fta metrica onde começa e termina 
# vamos pegar essa fita e cortar em pedacinhos iguas , para cada uma dos nossos pontos 
t = np.linspace(0, 10, n)
#coreografia dos dados: Distribuimos os dados em uma ordem,
#Ou seja: as duas ordens juntas fazem girar, e o eixo Z sobe
x, y, z = np.cos(t), np.sin(t), t

#Configurando o grafico:
fig = go.Figure(data=[go.Scatter3d(
    x=x, y=y, z=z, 
    mode='markers+lines',
    marker = dict(
        size=5,
        color=z,
        colorscale='Viridis',
        opacity=0.8
    ),
    line=dict(
        color='darkblue',
        width=2
    )
)])
fig.update_layout(
    title = "Navegação 3d interativo",
    margin = dict(l=0, r=0, b=0, t=40),
    scene = dict(
        xaxis_title = 'Eixo X',
        yaxis_title = 'Eixo Y',
        zaxis_title = 'Eixo Z'
    )
)
#inicializando o App Dash
app = dash.Dash(__name__)
app.layout = html.Div([
    html.H1(
        "Dashboard Plotly 3D",
        style={
            'textAling':'center',
            'fontFamily':'Arial'
        }
    ),
html.P(
    "Use o mouse para rptacionar, o scroll para zoom e o botão direito para arrastar",
    style={
        'textAling':'center'
    }
),
dcc.Graph(
    id='graph-3d',
    figure=fig,
    style={'height': '80vh'}
)
])
if __name__ == '__main__':
    app.run(debug=True)