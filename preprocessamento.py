import plotly.express as px 
import pandas as pd

def preparando_dados(caminho):
    df = pd.read_csv(caminho)

    df = df.rename(columns={'Dish Name': 'Nome do Alimento', 'Country': 'País', 'Region/City': 'Região/Cidade', 'Ingredients': 'Ingredientes', 'Description': 'Descricao', 'Cooking Method': 'Metodo de Preparo', 'Typical Price (USD)': 'Preco Tipico em dolares (USD)', 'Vegetarian': 'É Vegetariano? S ou N'})

    df['Preco Tipico em dolares (USD)'].astype(int)

    df = df.drop_duplicates()

    print('Salvo de acordo!')
    
    return df

df = preparando_dados('comidas/Planilha - FoodStatics.csv')

df.to_csv('comidas/FoodStatics.csv', index=False)