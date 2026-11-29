from dash import Dash, html, dcc, callback, Output, Input
import pandas as pd
import plotly.express as px

df = pd.read_csv('comidas/FoodStatics.csv')

df = df.dropna(subset=['Preco Tipico em dolares (USD)'])
df['Preco Tipico em dolares (USD)'] = df['Preco Tipico em dolares (USD)'].astype(float)

paises = sorted(df['País'].unique())
preco_min = df['Preco Tipico em dolares (USD)'].min()
preco_max = df['Preco Tipico em dolares (USD)'].max()

app = Dash()

app.layout = html.Div([
    html.H1('FoodStatics - Comidas de rua pelo mundo'),
    html.P('Escolha os países e a faixa de preço para atualizar os gráficos'),
    html.Div(
        [
        dcc.Dropdown(
            options=paises,
            value=paises,
            multi=True,
            id='menu'),
        dcc.RangeSlider(
            min=preco_min,
            max=preco_max,
            step=0.01,
            value=[preco_min, preco_max],
            marks={preco: f'US$ {preco}' for preco in range(1, 6)},
            id='preco'
            ),
        dcc.Graph(
            id='grafico_comidas'
            ),
        dcc.Graph(
            id='grafico_preco'
            ),
        ]
    )
])


@callback(
    Output('grafico_comidas', 'figure'),
    Output('grafico_preco', 'figure'),
    Input('menu', 'value'), 
    Input('preco', 'value') 
    )
def atualizar(paises_escolhidos, preco):
    dff = df[df['País'].isin(paises_escolhidos)]
    dff = dff[dff['Preco Tipico em dolares (USD)'] >= preco[0]]
    dff = dff[dff['Preco Tipico em dolares (USD)'] <= preco[1]]

    comidas = dff.groupby('País')['Nome do Alimento'].nunique().reset_index()
    comidas = comidas.sort_values('Nome do Alimento', ascending=False)
    grafico_comidas = px.bar(comidas, x='País', y='Nome do Alimento',
                             title='Quantidade de comidas diferentes por país',
                             text_auto=True,
                             labels={'Nome do Alimento': 'Comidas diferentes'})

    precos = dff.groupby('País')['Preco Tipico em dolares (USD)'].mean().reset_index()
    precos = precos.sort_values('Preco Tipico em dolares (USD)')
    grafico_preco = px.bar(precos, x='País', y='Preco Tipico em dolares (USD)',
                           title='Preço médio por país (do mais barato para o mais caro)',
                           text_auto='.2f',
                           labels={'Preco Tipico em dolares (USD)': 'Preço médio (US$)'})

    return grafico_comidas, grafico_preco

if __name__ == '__main__':
    app.run(debug=True)
