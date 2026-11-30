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
        ]),

    html.H1('Veja os ingredientes mais utilizados nos países (formato pizza), e países com mais quantidades de alimento'),

    html.Div(
        [
        dcc.Graph(
            id='grafico_ingredientes'
            ),
        dcc.Graph(
            id='grafico_comidas_paises'
            ),
        ])
])


@callback(
    Output('grafico_comidas', 'figure'),
    Output('grafico_preco', 'figure'),
    Output('grafico_ingredientes', 'figure'),
    Output('grafico_comidas_paises', 'figure'),
    Input('menu', 'value'), 
    Input('preco', 'value'),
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

    lista_ing = dff['Ingredientes'].dropna().str.split(',').explode().str.strip()
    ingredientes = lista_ing.value_counts().reset_index()
    ingredientes.columns = ['Ingrediente', 'Quantidade']
    ingredientes = ingredientes.head(10)
    grafico_ingredientes = px.pie(ingredientes, names='Ingrediente', values='Quantidade',
                                  title='Quais são os ingredientes mais utilizados?')

    comidas_paises = df.groupby('País')['Nome do Alimento'].count().reset_index()
    comidas_paises = comidas_paises.sort_values('Nome do Alimento', ascending=False)
    grafico_comidas_paises = px.bar(comidas_paises, x='País', y='Nome do Alimento',
                             title='Países com mais quantidades de alimento',
                             text_auto=True,
                             labels={'Nome do Alimento': 'Quantidade de alimentos'})

    return grafico_comidas, grafico_preco, grafico_ingredientes, grafico_comidas_paises

if __name__ == '__main__':
    app.run(debug=True)