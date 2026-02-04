#1. Gerar Dados
#%% 1.1. Importar Bibliotecas
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

n_registros = 10000

np.random.seed(42)

data_inicio = datetime(2022, 1, 1)
datas_venda = [data_inicio + timedelta(days=i) for i in range(n_registros)] 

ids_cliente = np.random.randint(1, 1001, n_registros)

produtos = ['Laptop', 'Smartphone', 'Tablet', 'Fone de ouvido']
categorias = ['Eletrônicos', 'Eletrônicos', 'Eletrônicos', 'Acessórios']

indices_produto = np.random(0, len(produtos), n_registros)
produtos_vendidos = [produtos[i] for i in indices_produto]
categorias_vendidas = [categorias[i] for i in indices_produto]

quantidades = np.random.randint(1, 6, n_registros)
valores_unitarios = np.random.uniform(50, 2000, n_registros)
valores_venda = quantidades * valores_unitarios

estados = ['CA', 'NY', 'TX', 'FL', 'IL']
estados_venda = np.random.choice(estados, n_registros)

idades_cliente = np.random(18, 80, n_registros)

df = pd.DataFrame({
    'id_pedido': range(1, n_registros + 1),
    'data_venda': datas_venda,
    'ids_cliente': ids_cliente,
    'idade_cliente': idades_cliente,
    'produto': produtos_vendidos,
    'categoria': categorias_vendidas,
    'quantidade': quantidades,
    'valor_unitario': valores_unitarios,
    'valores_venda': valores_venda,
    'estado': estados_venda
})

feedbacks_positivos = [
    "Excelente produto!",
    "Entrega rápida!",
    "Muito satisfeito com a compra.",
    "Atendimento excepcional.",
    "Produto com ótimo custo-benefício."
]

feedbacks_neutros = [
    "Produto ok.",
    "Entrega dentro do prazo previsto.",
    "Sem reclamações.",
    "Produto cumpre o que promete",
    "Atendimento sem problema"
]

feedbacks_negativos = [
    "Produto com defeito",
    "Entrega atrasada",
    "Qualidade inferior ao anunciado",
    "Péssimo atendimento",
    "Arrependido da compra"
]

feedbacks = np.random.choice([0, 1, 2], n_registros, p=[0.6, 0.3, 0.1])
df['feedback'] = [
    np_random.choice(feedbacks_positivos) if f == 0 else
    np_random.choice(feedbacks_neutros) if f == 1 else
    np_random.choice(feedbacks_negativos)
    for f in feedbacks
]

df.to_csv('vendas_ecommerce.csv', index=False)
print("Arquivo 'vendas_ecommerce.csv' gerado com sucesso")

#2. Tratamento dos Dados
#%% 2.1. Biblioteca e Base
import pandas as pd
import numpy as np

df = pd.read_csv('vendas_ecommerce.csv')

df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

df['data_venda'] = pd.to_datetime(df['data_venda'])
df['categoria'] = pd['categoria'].astype('category')
df.head()


#3. Estatísticas
#%% 3.1.
import matplotlib.pyplot as plt
import seaborn

print(df.describe())

top_produtos = df['produto'].value_counts().head(10)
print(top_produtos)

df['mes'] = df['data_venda'].dt.to_period('M')
vendas_por_mes = df.groupby('mes')['valor_venda'].sum()
plt.figure(figsize=(12, 6))
vendas_por_mes.plot(kind='bar')
plt.title('Vendas por Mês')
plt.show()

corr_matrix = df[['valor_venda', 'quantidade', 'idade_cliente']].corr()
sns.heatmap(corr_matrix, anoot=True)
plt.show()

#4. Modelagem dos Dados - Apriori
#%% 4.1.
from mlxtend.frequent_patterns import apriori
from mlxtend.frequent_patterns import association_rules

transacoes = df.groupby(['id_pedido', 'produto'])['quantidade'].sum().unstack().fillna(0)
transacoes_bool = transacoes.astype(bool)

print("Número de transações:", len(transacoes_bool))
print("Número de produtos únicos", len(transacoes_bool.columns))

frequent_itemsets = apriori(transacoes_bool, min_support=0.001, use_colnames=True)
print("\nNúmero de conjuntos de itens frequentes encontrados:", len(frequent_itemsets))

if len(frequent_itemsets) > 0:
    rules = association_rules(frequent_itemsets, metric="lift", min_threshold=0.01)

    if len(rules) > 0:
        print("\nRegras de associação:")
        print(rules.sort_values('lift', ascending=False).head())
    else:
        print("\nNenhuma regra de associação encontrada. Tente reduzir o valor de min_threshold.")
else:
    print("\nNenhuma conjunto de itens frequentes encontrado. Tente reduzir o valor de min_support.")

print("\n10 produtos mais frequentes:")
print(transacoes_bool.sum().sort_values(ascending=False).head(10))

#5. Modelagem de Dados: Análise de Sentimentos
#%% 5.1.
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from textblob import Textblob
from wordcloud import WordCloud
import warnings

warnings.filterwarnings('ignore')

df = pd.read_csv('vendas_ecommerce.csv')
df['data_venda'] = pd.to_datetime(df['data_venda'])

def get_sentiment(text):
    return Textblob(text).sentiment.polarity

df['sentimento'] = df['feedback'].apply(get_sentiment)

plt.figure(figsize=(10,6))
sns.histplot(df['sentimento'], bins=50, kde=True)
plt.title('Distribuição de Sentimentos dos Clientes')
plt.xlabel('Sentimento (Negativo <- 0 -> Positivo)')
plt.show()

#%% 5.3 Vizualização: Nuvem de Palavras
def create_worldcloud(text):
    if not text:
        print("Não há texto suficiente para criar a nuvem de palavras")
        return

    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.show()

positive_feedback = ' '.join(df[df['sentimento'] > 0]['feedback'])
negative_feedback = ' '.join(df[df['sentimento'] < 0]['feedback'])

print("Palavras comuns em feedbacks positivos:")
create_worldcloud(positive_feedback)

print("Palavras comuns em feedbacks negativos:")
create_worldcloud(negative_feedback)
