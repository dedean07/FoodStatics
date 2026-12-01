from dash import Dash, html, dcc, callback, Output, Input
import pandas as pd
import plotly.express as px

COL_PRECO = 'Preco Tipico em dolares (USD)'

df = pd.read_csv('comidas/FoodStatics.csv')
df.columns = df.columns.str.strip()

df = df.dropna(subset=[COL_PRECO, 'País'])
df[COL_PRECO] = pd.to_numeric(df[COL_PRECO], errors='coerce')
df = df.dropna(subset=[COL_PRECO])

paises = sorted(df['País'].unique())
preco_min = float(df[COL_PRECO].min())
preco_max = float(df[COL_PRECO].max())

app = Dash()

app.layout = html.Div([
    html.H1('FoodStatics - Comidas de rua pelo mundo'),
    html.P('Escolha os países e a faixa de preço para atualizar os gráficos'),
    html.Div([
        dcc.Dropdown(
            options=paises,
            value=paises,
            multi=True,
            id='menu'
        ),
        dcc.RangeSlider(
            min=preco_min,
            max=preco_max,
            step=0.01,
            value=[preco_min, preco_max],
            marks={preco: f'US$ {preco}' for preco in range(1, 6)},
            id='preco'
        ),
        dcc.Graph(id='grafico_comidas'),
        dcc.Graph(id='grafico_preco'),
    ]),

    html.H1('Veja os ingredientes mais utilizados nos países (formato pizza), e países com mais quantidades de alimento'),

    html.Div([
        dcc.Graph(id='grafico_ingredientes'),
        dcc.Graph(id='grafico_comidas_paises'),
        dcc.Graph(id='grafico_preparos'),
        dcc.Graph(id='grafico_veg_pais'),
        dcc.Graph(id='grafico_hierarquia'),
    ])
])


@callback(
    Output('grafico_comidas', 'figure'),
    Output('grafico_preco', 'figure'),
    Output('grafico_ingredientes', 'figure'),
    Output('grafico_comidas_paises', 'figure'),
    Output('grafico_preparos', 'figure'),
    Output('grafico_veg_pais', 'figure'),
    Output('grafico_hierarquia', 'figure'),
    Input('menu', 'value'),
    Input('preco', 'value'),
)
def atualizar(paises_escolhidos, preco):
    paises_filtro = paises_escolhidos if paises_escolhidos else []
    preco_baixo, preco_alto = preco if preco else [preco_min, preco_max]

    dff = df[
        df['País'].isin(paises_filtro)
        & (df[COL_PRECO] >= preco_baixo)
        & (df[COL_PRECO] <= preco_alto)
    ]

    comidas = dff.groupby('País')['Nome do Alimento'].nunique().reset_index()
    comidas = comidas.sort_values('Nome do Alimento', ascending=False)
    grafico_comidas = px.bar(
        comidas,
        x='País',
        y='Nome do Alimento',
        title='Quantidade de comidas diferentes por país',
        text_auto=True,
        labels={'Nome do Alimento': 'Comidas diferentes'}
    )

    precos = dff.groupby('País')[COL_PRECO].mean().reset_index()
    precos = precos.sort_values(COL_PRECO)
    grafico_preco = px.bar(
        precos,
        x='País',
        y=COL_PRECO,
        title='Preço médio por país (do mais barato para o mais caro)',
        text_auto='.2f',
        labels={COL_PRECO: 'Preço médio (US$)'}
    )

    lista_ing = dff['Ingredientes'].dropna().str.split(',').explode().str.strip()
    ingredientes = lista_ing.value_counts().reset_index()
    ingredientes.columns = ['Ingrediente', 'Quantidade']
    ingredientes = ingredientes.head(10)
    grafico_ingredientes = px.pie(
        ingredientes,
        names='Ingrediente',
        values='Quantidade',
        title='Quais são os ingredientes mais utilizados?'
    )

    comidas_paises = df.groupby('País')['Nome do Alimento'].count().reset_index()
    comidas_paises = comidas_paises.sort_values('Nome do Alimento', ascending=False)
    grafico_comidas_paises = px.bar(
        comidas_paises,
        x='País',
        y='Nome do Alimento',
        title='Países com mais quantidades de alimento',
        text_auto=True,
        labels={'Nome do Alimento': 'Quantidade de alimentos'}
    )

    preparos = dff.groupby('Metodo de Preparo')['Nome do Alimento'].count().reset_index()
    preparos = preparos.sort_values('Nome do Alimento', ascending=False)
    grafico_preparos = px.bar(
        preparos,
        x='Metodo de Preparo',
        y='Nome do Alimento', 
        title='Metódos de preparo mais comuns',
        text_auto=True,
        labels={
            'Metodo de Preparo': 'Método de preparo',
            'Nome do Alimento': 'Quantidade de alimentos'
        }
    )

    veg_pais = (
        dff.groupby(['País', 'É Vegetariano? Sim ou Não'])['Nome do Alimento']
        .count()
        .reset_index(name='Quantidade')
    )

    grafico_veg_pais = px.bar(
        veg_pais,
        x='País',
        y='Quantidade',
        color='É Vegetariano? Sim ou Não',
        barmode='group',
        title='Opções Vegetarianas vs. Não vegetariano por país',
        text_auto=True,
        labels={'É vegetariano? Sim ou Não': 'Vegetariano'}
    )

    col_veg = 'É Vegetariano? Sim ou Não'
    col_prep = 'Metodo de Preparo'
    col_preco = 'Preco Tipico em dolares (USD)'

    hierarquia = (
        dff.groupby([col_veg, col_prep, 'País'], dropna=False)
        .agg(
            Quantidade=('Nome do Alimento', 'count'),
            Preco_Medio=(col_preco, 'mean')
        )
        .reset_index()
    )

    grafico_hierarquia = px.treemap(
        hierarquia,
        path=[col_veg, col_prep, 'País'],
        values='Quantidade',
        color='Preco_Medio',
        color_continuous_scale='RdYlGn_r',
        title='Hierarquia: Vegetariano, Preparo e País (cor = preço médio em US$)',
        labels={
            col_veg: 'Vegetariano?',
            col_prep: 'Método de preparo',
            'Quantidade': 'Quantidade',
            'Preco_Medio': 'Preço médio (US$)'
        }
    )

    return grafico_comidas, grafico_preco, grafico_ingredientes, grafico_comidas_paises, grafico_preparos, grafico_veg_pais, grafico_hierarquia,


if __name__ == '__main__':
    app.run(debug=True)