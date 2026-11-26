import plotly.express as px 
import pandas as pd

def preparando_dados(caminho):
    df = pd.read_csv(caminho)

    df = df.rename(columns={'Dish Name': 'Nome do Alimento', 'Country': 'País', 'Region/City': 'Região/Cidade', 'Ingredients': 'Ingredientes', 'Description': 'Descricao', 'Cooking Method': 'Metodo de Preparo', 'Typical Price (USD)': 'Preco Tipico em dolares (USD)', 'Vegetarian': 'É Vegetariano? S ou N'})

    df = df.drop_duplicates()

    df = df.drop(columns=['Descricao'])

    metodo_preparo = df.assign(Metodo de Preparo=df['Metodo de Preparo'].str.split(','))
    metodo_preparo = metodo_preparo.explode('Metodo de Preparo')
    metodo_preparo['Metodo de Preparo'] = metodo_preparo['Metodo de Preparo'].str.strip()
    
    # df['Metodo de Preparo'] = df['Metodo de Preparo'].replace({})

    print(df['Metodo de Preparo'].info())
    return df

df = preparando_dados('comidas/Planilha - FoodStatics.csv')

df.to_csv('comidas/FoodStatics.csv', index=False)

print('Salvo de acordo!')