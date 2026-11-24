import plotly.express as px 
import pandas as pd

def preparando_dados(caminho):
    df = pd.read_csv(caminho)

    df = df.rename(columns={'Food Name': 'Nome do Alimento', 'Country/Region': 'País / Região', 'Description': 'Descrição', 'Calories': 'Calorias', 
    'Serving Type': 'Estado da Comida', 'Main Ingredients': 'Ingredientes Principais', 'Category': 'Categoria', 'Preparation Time': 'Tempo de Preparação', 'Popularity Rank': 'Ranque de Popularidade'})

    df['Tempo de Preparação'].astype(int)
    df['Ranque de Popularidade'].astype(int)

    print('Salvo de acordo!')
    return df

df = preparando_dados('comidas/comidas_sem_processamento.csv')

df.to_csv('comidas/FoodStatics.csv', index=False)