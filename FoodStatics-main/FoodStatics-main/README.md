Olá!

Esta é a entrega da atividade de Pré-Processamento.

Grupo composto por:

- André de Souza Oliveira
- Andrei de Oliveira Machado
- Deivid Felipe da Silva
- Mateus Murilo Heidecke

Nome do Projeto: FoodStatics - projeto que indicará as estatísticas relacionadas ao consumo de alimentos, e muito mais!

André - Arquivo preprocessamento.py: 
    Na linhas 13 a 26, houve o uso de IA com o objetivo de conseguir traduzir os ingredientes do Inglês ao Português.
    Pois, houve dificuldade para manter os ingredientes na mesma coluna, por isso o usamos deste artifício.

    É criado uma lista, com os nomes em Inglês e Português, e ela é transformada em dicionário para conseguir concentrar as informações.
    Logo após esta etapa, é chamada '.strip' para retirar os espaços com '*', e alterar para os ingredientes na língua Portuguesa.


André - Arquivo app.py: 
    Na linhas 83 a 92, houve o uso de IA com o objetivo de elaborar os gráficos sobre: "País com mais ingredientes" e "País com mais ingredientes únicos".
    
    Para o primeiro gráfico, é criado uma variável que conta os ingredientes mais utilizados nos países.
    Logo em seguida, é criado o gráfico em formato de pizza, passando os valores de "Ingrediente" (através da separação dos ingredientes - que estavam juntos) e "Quantidade" (que conta através do '.count' quantos ingredientes tem por país).

    Para o segundo gráfico, é criado uma variável que conta as maiores quantidades de alimento por país.
    Logo em seguida, é criado o gráfico passando os valores, x='País' (que ficará na horizontal) e y='Nome do Alimento' (que ficará na vertical - sendo o principal valor deste gráfico);