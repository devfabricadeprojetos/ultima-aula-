import numpy as np
import pandas as pd
import dash
from dash import dcc, html
import plotly.express as px

df = pd.read_excel(r'C:\Users\sabado\Desktop\Elias\Final\bebidas.xlsx')

df['nivel_consumo'] = np.where(
    df['total_litres_of_pure_alcohol'] > 10,'Alto (>10L)', "Normal/Baixo(<10L)")
                         
df_top20 = df.sort_values(by='total_litres_of_pure_alcohol', ascending=False).head(20) 


fig = px.bar(
    df_top20,
    x='country',
    y=['beer_servings', 'spirit_servings', 'wine_servings'],
    title="Composição do consumo de bebidas:Top 20 Paises",
    labels={
        'values':'Quantidade de Doses',
        'variable': 'Tipo de Bebida',
        'country':'Pais'
    },
    barmode= 'stack',
    color_discrete_sequence=['#F2C14E','#5D5D5D', '#8C271E']
)

newnames = {
    'beer_servings':'Cerveja',
    'spirit_servings':'Destilados',
    'wine_servings':'Vinho'
    }
fig.for_each_trace(lambda t: t.update(name= newnames.get(t.name),
                        legendgroup = newnames.get(t.name,t.name),
                        hovertemplate = t.hovertemplate.replace(t.name,newnames.get(t.name,t.name))))

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'fontFamily': 'Arial'},
    children=[
        html.H1(
            "Dashboard Global de consumo de Alcohol",
            style={'textAling':'center','color':'#666'}
        ),
        html.P(
            "Doses consumidas",
            style={'textAling':'center','color':'#222'}
        ),
        dcc.Graph(
            id='grafico-barras-empilhadas',
            figure=fig
        )
    ]
)
if __name__ == '__main__':
    app.run(debug=True)