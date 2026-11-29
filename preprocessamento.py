import pandas as pd

def preparando_dados(caminho):
    df = pd.read_csv(caminho)

    df = df.rename(columns={'Dish Name': 'Nome do Alimento', 'Country': 'País', 'Region/City': 'Região/Cidade', 'Ingredients': 'Ingredientes', 'Description': 'Descricao', 'Cooking Method': 'Metodo de Preparo', 'Typical Price (USD)': 'Preco Tipico em dolares (USD)', 'Vegetarian': 'É Vegetariano? Sim ou Não'})

    df = df.drop_duplicates()

    df = df.drop(columns=['Descricao'])

    # Separando e Traduzindo - Ingredientes:
    traducao_ingredientes = {
        'Octopus': 'Polvo', 'Flour Batter': 'Massa de Farinha', 'Bonito Flakes': 'Flocos de bonito', 'Green Onions': 'Cebolinha', 'Potato': 'Batata', 'Spices': 'Temperos', 'Bread Bun': 'Pão macio', 
        'Batter': 'Polme', 'Sugar': 'Açúcar', 'Oil': 'Óleo', 'Flatbread': 'Pão folha', 'Egg': '1 Ovo', 'Chicken': 'Frango', 'Onions': 'Cebolas', 'Rice Noodles': 'Macarrão de Arroz', 'Eggs': 'Mais do que 1 ovo',
        'Peanuts': 'Amendoim', 'Bean Sprouts': 'Broto de feijão', 'Semolina': 'Sêmola', 'Tamarind': 'Tamarindo', 'Chickpeas': 'Grão-de-bico', 'Flour': 'Farinha', 'Red Bean Paste': 'Pasta de feijão vermelho', 
        'Dough': 'Massa', 'Spinach': 'Espinafre', 'Cheese': 'Queijo', 'Lamb Intestines': 'Intestino de cordeiro', 'Bread': 'Pão', 'Roti': 'Roti (pão indiano)', 'Cotton Candy': 'Algodão-doce', 'Noodles': 'Macarrão', 
        'Pork': 'Carne de porco', 'Cabbage': 'Repolho', 'Yakisoba Sauce': 'Molho para yakisoba', 'Tortilla': 'Tortilha', 'Mushrooms': 'Cogumelos', 'Corn': 'Milho', 'Mayo': 'Maionese', 'Chili Powder': 'Pimenta em pó', 
        'Sausage': 'Salsicha', 'Bun': 'Pão de hot dog', 'Mustard': 'Mostarda', 'Pineapple': 'Abacaxi', 'Cilantro': 'Coentro', 'Sesame Seeds': 'Sementes de gergelim', 'Yeast': 'Fermento biológico', 'Garlic': 'Alho', 
        'Soy Sauce': 'Molho Shoyu', 'Beef': 'Carne bovina', 'Roll': 'Pão tipo baquete', 'Herbs': 'Ervas', 'Tahini Sauce': 'Molho tahine', 'Olive Oil': 'Azeite de oliva', 'Meat': 'Carne', 'Pita Bread': 'Pão sírio', 
        'Garlic Sauce': 'Molho de alho', 'Pickles': 'Picles', 'Sauce': 'Molho', 'Vegetables': 'Legumes', 'Skewers': 'Espetinhos', 'Lentils': 'Lentilhas', 'Rice': 'Arroz', 'Pasta': 'Macarrão / massa', 'Tomato Sauce': 'Molho de tomate'
    }

    traducao = dict(sorted(traducao_ingredientes.items(), key=lambda x: len(x[0]), reverse=True))

    df['Ingredientes'] = df['Ingredientes'].str.strip('"').replace(traducao, regex=True)

    # Tradução - Método de Preparo:
    df['Metodo de Preparo'] = df['Metodo de Preparo'].replace(
        {'Fried': 'Frito', 'Grilled': 'Grelhado', 'Stir-Fried': 'Salteado', 'Assembled': 'Montado', 'Baked': 'Assado', 
         'Boiled/Grilled': 'Cozido/Grelhado', 'Pan-Fried': 'Dourar Fritura', 'Stewed': 'Ensopado', 'Boiled': 'Cozido'})

    # Tradução - É Vegetariano? Sim ou Não:
    df['É Vegetariano? Sim ou Não'] = df['É Vegetariano? Sim ou Não'].replace({'Yes': 'Sim', 'No': 'Não'})

    # Tradução - Região/Cidade:
    df['Região/Cidade'] = df['Região/Cidade'].replace(
        {'Tokyo': 'Tóquio', 'Delhi': 'Délhi', 'Izmir': 'Esmirna', 'New York': 'Nova Iorque', 
         'Mexico City': 'Cidade do México', 'Istanbul': 'Istambul', 'Philadelphia': 'Filadélfia', 
         'Beirut': 'Beirute'})

    # Tradução - País:
    df['País'] = df['País'].replace(
        {'Japan': 'Japão', 'India': 'Índia', 'USA': 'Estados Unidos', 'Thailand': 'Tailândia',
        'Turkey': 'Turquia', 'Mexico': 'México', 'Lebanon': 'Líbano',
        'South Africa': 'África do Sul', 'Nigeria': 'Nigéria', 'Egypt': 'Egito'})

    # Tradução - País:
    df['Nome do Alimento'] = df['Nome do Alimento'].replace({'Hot Dog': 'Cachorro-quente'})
    
    return df

df = preparando_dados('comidas/Planilha - FoodStatics.csv')

df.to_csv('comidas/FoodStatics.csv', index=False, encoding='UTF-8')

print('Salvo de acordo!')