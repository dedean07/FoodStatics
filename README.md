Olá!

Esta é a entrega da atividade de Pré-Processamento.

Grupo composto por:

- André de Souza Oliveira
- Andrei de Oliveira Machado
- Deivid Felipe da Silva
- Mateus Murilo Heidecke

Nome do Projeto: FoodStatics

📝 Descrição: Projeto constitui em um dashboard com gráficos, onde mostra informações de comidas, ingredientes, países, etc.

🔗 Link do dataset: https://www.kaggle.com/datasets/benjnb/global-street-food-dataset

⬇️ Como instalar?
1. Faça o download deste repositório através de: *Code* - *Download ZIP* ou *Clone pelo cmd*.
2. Depois, extraia seu arquivo e clique no diretório da pasta, informando: "cmd";
3. Assim que aberto o prompt de comando, digite "pip install dash pandas dash-bootstrap-components"
4. Logo após a instalação, digite "python app.py" ou "py app.py"
5. Pronto, o site estará rodando e mostrará os gráficos de acordo.

*André - Arquivo preprocessamento.py:*

Na linhas 13 a 26, houve o uso de IA com o objetivo de conseguir traduzir os ingredientes do Inglês ao Português.
Pois, houve dificuldade para manter os ingredientes na mesma coluna, por isso o usamos deste artifício.
É criado uma lista, com os nomes em Inglês e Português, e ela é transformada em dicionário para conseguir concentrar as informações.
Logo após esta etapa, é chamada '.strip' para retirar os espaços com '*', e alterar para os ingredientes na língua Portuguesa.


*André - Arquivo app.py:*

Na linhas 83 a 92, houve o uso de IA com o objetivo de elaborar os gráficos sobre: "País com mais ingredientes" e "País com mais ingredientes únicos".
Para o primeiro gráfico, é criado uma variável que conta os ingredientes mais utilizados nos países.
Logo em seguida, é criado o gráfico em formato de pizza, passando os valores de "Ingrediente" (através da separação dos ingredientes - que estavam juntos) e "Quantidade" (que conta através do '.count' quantos ingredientes tem por país).
Para o segundo gráfico, é criado uma variável que conta as maiores quantidades de alimento por país.
Logo em seguida, é criado o gráfico passando os valores, x='País' (que ficará na horizontal) e y='Nome do Alimento' (que ficará na vertical - sendo o principal valor deste gráfico);


*Deivid - Uso de IA:*

Foi feito o uso de Ia para o tratamento das tabelas, que serão usadas.
Álem do tratamento de erros no decorer do projeto.

*Mateus - Arquivo app.py:*

Feito graficos sobre metodos de preparo mais comuns, Se é vegetariano sim e não, e hierarquia que agrupa por vegetarianismo, método de preparo de país, com tamanho peça quantidade e cor pelo preço médio em US$. 
Foi usado IA para gerar o código. Mas escrito e testado a mão no projeto, modificando apenas o app.py. 