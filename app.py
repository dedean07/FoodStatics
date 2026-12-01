
from pathlib import Path

from dash import Dash, html, dcc, callback, Output, Input, State, ctx, dash_table
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px


# Carregamento dos dados

COL_PRECO = 'Preco Tipico em dolares (USD)'
COL_CIDADE = 'Região/Cidade'
COL_PREPARO = 'Metodo de Preparo'
COL_VEG = 'É Vegetariano? Sim ou Não'

pasta = Path(__file__).resolve().parent

df = pd.read_csv(pasta / 'comidas' / 'FoodStatics.csv')
df.columns = df.columns.str.strip()

df[COL_PRECO] = pd.to_numeric(df[COL_PRECO], errors='coerce')
df = df.dropna(subset=[COL_PRECO, 'País'])

paises = sorted(df['País'].unique())

preco_min = float(df[COL_PRECO].min())
preco_max = float(df[COL_PRECO].max())


# Cores dos gráficos

VERDE = '#389c85'
AZUL = '#5686b3'
LARANJA = '#c59a62'
VERMELHO = '#b56e69'
ROXO = '#9685b5'

CORES = [
    VERDE,
    AZUL,
    LARANJA,
    VERMELHO,
    ROXO,
    '#6e9eac',
    '#8294ad',
    '#9cad76',
    '#b58ba0',
    '#a87e66'
]


app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.DARKLY],
    assets_folder=str(pasta / 'assets')
)

app.title = 'FoodStatics'


# Cards dos indicadores

def indicador(titulo, id_valor):

    return html.Div([
        html.Div(titulo, className='kpi-label'),
        html.H2('—', id=id_valor, className='kpi-value')
    ], className='glass kpi')


# Cards dos gráficos

def painel(id_grafico, titulo):

    return html.Div([

        html.H3(titulo, className='chart-title'),

        html.Div([

            dcc.Graph(
                id=id_grafico,
                responsive=True,
                config={
                    'displaylogo': False
                },
                className='chart'
            )

        ], className='graph-container')

    ], className='glass chart-card')


# Colunas da tabela

colunas = [
    {'name': 'Alimento', 'id': 'Nome do Alimento'},
    {'name': 'País', 'id': 'País'},
    {'name': 'Cidade / região', 'id': COL_CIDADE},
    {'name': 'Ingredientes', 'id': 'Ingredientes'},
    {'name': 'Preparo', 'id': COL_PREPARO},
    {'name': 'Preço (US$)', 'id': COL_PRECO, 'type': 'numeric'},
    {'name': 'Vegetariano?', 'id': COL_VEG}
]


# Interface

app.layout = dbc.Container([

    html.Main([

        html.Div([

            html.H1('FoodStatics: Comidas de rua pelo mundo')

        ], className='intro'),


        # Filtros

        html.Div([

            html.Div([

                html.Label('País'),

                dcc.Dropdown(
                    id='menu',
                    options=paises,
                    value=[],
                    multi=True,
                    placeholder='Todos os países'
                )

            ], className='filter-field'),


            html.Div([

                html.Label('Cidade / região'),

                dcc.Dropdown(
                    id='cidade',
                    placeholder='Todas as cidades',
                    clearable=True
                )

            ], className='filter-field'),


            html.Div([

                html.Label('Preço (US$)'),

                dcc.RangeSlider(
                    id='preco',
                    min=preco_min,
                    max=preco_max,
                    step=0.01,
                    value=[preco_min, preco_max],
                    tooltip={'placement': 'bottom'}
                )

            ], className='filter-field price-field'),


            dbc.Button(
                'Limpar',
                id='limpar',
                n_clicks=0,
                outline=True,
                color='light',
                className='reset-btn'
            )

        ], className='filters-grid'),


        # Indicadores

        html.Div([

            indicador('Registros', 'total'),

            indicador('Países', 'total_paises'),

            indicador('Preço médio', 'media'),

            indicador('Vegetarianos', 'vegetarianos')

        ], className='kpi-grid'),


        # Gráficos principais

        html.H2(
            'Visão geral',
            className='section-heading'
        ),

        html.Div([

            painel(
                'grafico_comidas',
                'Variedade por país'
            ),

            painel(
                'grafico_ingredientes',
                'Ingredientes mais utilizados'
            ),

            painel(
                'grafico_preco',
                'Preço médio por país'
            )

        ], className='charts-grid three'),


        # Outros gráficos

        html.H2(
            'Distribuição dos alimentos',
            className='section-heading'
        ),

        html.Div([

            painel(
                'grafico_preparos',
                'Métodos de preparo'
            ),

            painel(
                'grafico_veg_pais',
                'Vegetarianos por país'
            ),

            painel(
                'grafico_comidas_paises',
                'Quantidade de registros por país'
            ),

            painel(
                'grafico_hierarquia',
                'Hierarquia dos alimentos'
            )

        ], className='charts-grid two'),


        # Tabela

        html.Div([

            html.H2(
                'Tabela de dados',
                className='section-title'
            ),

            dash_table.DataTable(
                id='tabela',
                columns=colunas,

                page_size=10,
                sort_action='native',
                filter_action='native',

                style_table={
                    'overflowX': 'auto',
                    'width': '100%'
                },

                style_cell={
                    'backgroundColor': '#17212b',
                    'color': '#dce3eb',
                    'border': '1px solid #293540',
                    'fontFamily': 'Arial',
                    'fontSize': '13px',
                    'padding': '12px',
                    'textAlign': 'left',
                    'minWidth': '110px',
                    'maxWidth': '280px',
                    'whiteSpace': 'normal',
                    'height': 'auto'
                },

                style_header={
                    'backgroundColor': '#202d38',
                    'color': '#e4eaf0',
                    'fontWeight': 'bold'
                },

                style_filter={
                    'backgroundColor': '#131c25',
                    'color': '#dce3eb'
                },

                style_data_conditional=[

                    {
                        'if': {'row_index': 'odd'},
                        'backgroundColor': '#1b2630'
                    },

                    {
                        'if': {'state': 'selected'},
                        'backgroundColor': '#233d3b',
                        'border': '1px solid #389c85'
                    },

                    {
                        'if': {'state': 'active'},
                        'backgroundColor': '#233d3b',
                        'border': '1px solid #389c85'
                    }

                ]
            )

        ], id='dados', className='glass table-card'),


        html.Footer(
            'FoodStatics',
            className='footer'
        )

    ], className='main-content')

], fluid=True, className='dashboard')


# Limpar filtros

@callback(
    Output('menu', 'value'),
    Output('preco', 'value'),
    Input('limpar', 'n_clicks'),
    prevent_initial_call=True
)
def limpar_filtros(n):

    return [], [preco_min, preco_max]


# Atualizar cidades de acordo com o país

@callback(
    Output('cidade', 'options'),
    Output('cidade', 'value'),

    Input('menu', 'value'),
    Input('limpar', 'n_clicks'),

    State('cidade', 'value')
)
def atualizar_cidades(paises_escolhidos, n, cidade):

    dados = df[df['País'].isin(paises_escolhidos or paises)]

    cidades = sorted(dados[COL_CIDADE].dropna().unique())

    if 'limpar.n_clicks' in ctx.triggered_prop_ids:
        cidade = None

    if cidade not in cidades:
        cidade = None

    return cidades, cidade


# Estilo dos gráficos

def estilizar(fig, legenda=False):

    fig.update_layout(

        template='plotly_dark',
        autosize=True,

        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',

        font={
            'family': 'Arial, sans-serif',
            'size': 11,
            'color': '#aab7c5'
        },

        margin={
            'l': 15,
            'r': 20,
            't': 20,
            'b': 20
        },

        showlegend=legenda,

        legend={
            'orientation': 'h',
            'y': -0.15,
            'x': 0,
            'font': {'size': 10}
        },

        hoverlabel={
            'bgcolor': '#202d38',
            'font_color': '#e4eaf0',
            'bordercolor': '#394957'
        },

        bargap=0.30,
        colorway=CORES

    )

    fig.update_xaxes(
        gridcolor='rgba(148,163,184,0.08)',
        zeroline=False,
        automargin=True,
        title=None
    )

    fig.update_yaxes(
        gridcolor='rgba(148,163,184,0.08)',
        zeroline=False,
        automargin=True,
        title=None
    )

    return fig


# Gráfico vazio

def grafico_vazio():

    fig = px.scatter()

    fig.add_annotation(
        text='Nenhum dado encontrado',
        x=0.5,
        y=0.5,
        xref='paper',
        yref='paper',
        showarrow=False
    )

    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)

    return estilizar(fig)


# Atualização dos gráficos

@callback(

    Output('grafico_comidas', 'figure'),
    Output('grafico_preco', 'figure'),
    Output('grafico_ingredientes', 'figure'),
    Output('grafico_comidas_paises', 'figure'),
    Output('grafico_preparos', 'figure'),
    Output('grafico_veg_pais', 'figure'),
    Output('grafico_hierarquia', 'figure'),

    Output('tabela', 'data'),

    Output('total', 'children'),
    Output('total_paises', 'children'),
    Output('media', 'children'),
    Output('vegetarianos', 'children'),

    Input('menu', 'value'),
    Input('preco', 'value'),
    Input('cidade', 'value')

)
def atualizar(paises_escolhidos, preco, cidade):

    minimo, maximo = preco or [preco_min, preco_max]

    dff = df[
        df['País'].isin(paises_escolhidos or paises)
        & df[COL_PRECO].between(minimo, maximo)
    ]

    if cidade:
        dff = dff[dff[COL_CIDADE] == cidade]

    if dff.empty:

        return (grafico_vazio(),) * 7 + (
            [], '0', '0', '—', '—'
        )


    # Variedade de pratos

    comidas = (
        dff.groupby('País')['Nome do Alimento']
        .nunique()
        .reset_index()
    )

    comidas = comidas.sort_values(
        'Nome do Alimento',
        ascending=False
    )

    g1 = px.bar(
        comidas,
        x='País',
        y='Nome do Alimento',
        text_auto=True,
        labels={'Nome do Alimento': 'Pratos diferentes'}
    )

    g1.update_traces(
        marker_color=VERDE,
        textposition='outside',
        cliponaxis=False
    )


    # Preço médio por país

    precos = (
        dff.groupby('País')[COL_PRECO]
        .mean()
        .reset_index()
    )

    precos = precos.sort_values(COL_PRECO)

    g2 = px.bar(
        precos,
        x='País',
        y=COL_PRECO,
        text_auto='.2f',
        labels={COL_PRECO: 'Preço médio (US$)'}
    )

    g2.update_traces(
        marker_color=AZUL,
        textposition='outside',
        cliponaxis=False
    )

    g2.update_yaxes(tickprefix='$')


    # Ingredientes

    lista_ing = (
        dff['Ingredientes']
        .dropna()
        .str.split(',')
        .explode()
        .str.strip()
    )

    ingredientes = lista_ing.value_counts().head(10).reset_index()

    ingredientes.columns = ['Ingrediente', 'Quantidade']

    g3 = px.pie(
        ingredientes,
        names='Ingrediente',
        values='Quantidade',
        hole=0.60,
        color_discrete_sequence=CORES
    )

    g3.update_traces(
        textinfo='none',
        marker={
            'line': {
                'color': '#17212b',
                'width': 2
            }
        }
    )


    # Quantidade de alimentos por país

    contagem = (
        dff.groupby('País')['Nome do Alimento']
        .count()
        .reset_index()
    )

    contagem = contagem.sort_values('Nome do Alimento')

    g4 = px.bar(
        contagem,
        x='Nome do Alimento',
        y='País',
        orientation='h',
        text_auto=True,
        labels={'Nome do Alimento': 'Registros'}
    )

    g4.update_traces(
        marker_color=AZUL,
        textposition='outside',
        cliponaxis=False
    )


    # Métodos de preparo

    preparos = (
        dff.groupby(COL_PREPARO)['Nome do Alimento']
        .count()
        .reset_index()
    )

    preparos = preparos.sort_values('Nome do Alimento')

    g5 = px.bar(
        preparos,
        x='Nome do Alimento',
        y=COL_PREPARO,
        orientation='h',
        text_auto=True,
        labels={
            'Nome do Alimento': 'Registros',
            COL_PREPARO: 'Método'
        }
    )

    g5.update_traces(
        marker_color=LARANJA,
        textposition='outside',
        cliponaxis=False
    )


    # Vegetarianos

    veg_pais = (
        dff.groupby(['País', COL_VEG])['Nome do Alimento']
        .count()
        .reset_index(name='Quantidade')
    )

    g6 = px.bar(
        veg_pais,
        x='País',
        y='Quantidade',
        color=COL_VEG,
        barmode='group',
        color_discrete_map={
            'Sim': VERDE,
            'Não': VERMELHO
        },
        labels={COL_VEG: 'Vegetariano?'}
    )


    # Gráfico hierárquico

    hierarquia = (
        dff.groupby([
            COL_VEG,
            COL_PREPARO,
            'País'
        ])
        .agg(
            Quantidade=('Nome do Alimento', 'count'),
            Preco_Medio=(COL_PRECO, 'mean')
        )
        .reset_index()
    )

    if hierarquia.empty:

        g7 = grafico_vazio()

    else:

        g7 = px.treemap(
            hierarquia,
            path=[
                COL_VEG,
                COL_PREPARO,
                'País'
            ],
            values='Quantidade',
            color='Preco_Medio',
            color_continuous_scale=[
                '#287b6b',
                '#5686b3',
                '#b56e69'
            ],
            labels={
                'Preco_Medio': 'Preço médio (US$)'
            }
        )

        g7.update_traces(
            marker={
                'line': {
                    'color': '#17212b',
                    'width': 2
                }
            }
        )

        g7.update_coloraxes(
            colorbar={
                'title': 'US$',
                'thickness': 10
            }
        )


    # Estilo dos gráficos

    figuras = [
        estilizar(g1),
        estilizar(g2),
        estilizar(g3, True),
        estilizar(g4),
        estilizar(g5),
        estilizar(g6, True),
        estilizar(g7)
    ]

    g3.update_layout(
        margin={'l': 10, 'r': 10, 't': 10, 'b': 80},
        legend={'y': -0.04}
    )

    g6.update_layout(legend_title_text='')


    # Tabela

    dados = dff.to_dict('records')


    # Indicadores

    total = f'{len(dff):,}'.replace(',', '.')

    total_paises = str(dff['País'].nunique())

    media = f'US$ {dff[COL_PRECO].mean():.2f}'.replace('.', ',')

    veg = f'{dff[COL_VEG].eq("Sim").mean() * 100:.1f}%'.replace('.', ',')


    return (
        *figuras,
        dados,
        total,
        total_paises,
        media,
        veg
    )


if __name__ == '__main__':
    app.run(debug=True)
