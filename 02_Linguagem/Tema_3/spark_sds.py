#%% 1. Biblioteca e Spark Session
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
import json
import csv
import random
from datetime import datetime, timedelta

spark = SparkSession.builder \
    .appName("Análise de Dados da Empresa") \
    .getOrCreate()


#%% 2. Gerar dados de vendas
def gerar_dados_vendas():
    produtos = ["Notebook", "Smartphone", "Tablet", "Fones de Ouvido", "Smartwatch"]
    with open('dados_vendas_csv', 'w', newline='') as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["id_venda", "id_produto", "produto", "quantidade", "preco", "data"])
        for i in range(1000):
            id_produto = random.randint(1, 5)
            escritor.writerow([
                i,
                id_produto,
                produtos[id_produto - 1],
                random.randint(1, 5),
                "{:.2f}".format(random.uniform(100, 1000)),
                (datetime.now() - timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d")
            ])

def gerar_dados_comportamento_cliente():
    acoes = ["visualizacao", "adicionar_ao_carrinho", "compra", "avaliacao"]
    dados = []
    for i in range(1000):
        dados.append({
            "id_cliente": random.randint(1, 100),
            "id_produto": random. randint(1, 5),
            "acao": random.choice(acoes),
            "data_hora": (datetime.now() - timedelta(minutes=random.randint(0, 1440))).isoformat
        })
    with open('comportamento_cliente_json', 'w') as arquivo:
        json.dump(dados, arquivo)

def gerar_dados_estoque():
    produtos = ["Notebook", "Smartphone", "Tablet", "Fones de Ouvido", "Smartwatch"]
    with open('dados_estoque.csv', 'w', newline='') as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["id_produto", "nome_produto", "quantidade", "ultima_atualizacao"])
        for i in range(1, 6):
            escritor.writerow([
                i,
                produtos[i - 1],
                random.randint(0, 1000),
                datetime.now()strftime("%Y-%m-%d %H:%M:%S")
            ])

gerar_dados_vendas()
gerar_dados_comportamento_cliente()
gerar_dados_estoque()


#%% 3. Carregar os dados
df_vendas = spark.read.cv("dados_vendas.csv", header= True, inferSchema=True)
df_comportamento_cliente = spark.read.json("comportamento_cliente.json")
df_estoque = spark.read.cv("dados_estoque.csv", header= True, inferSchema=True)

#%% 4. Processar os dados
resumo_vendas = df_vendas.groupyBy("id_produto", "produto") \
    .agg(sum("quantidade").alias("quantidade_total_vendida"),
         sum(col("quantidade") * col("preco")).alias("receita_total"))

resumo_comportamento_cliente = df_comportamento_cliente.groupBy("id_produto", "acao") \
    .count() \
    .groupBy("id_produto") \
    .agg(
        sum(when(col("acao")=="visualizacao", col("count")).otherwise(0)).alias("visualizcao_total"),
        sum(when(col("acao")=="adicionar_ao_carrinho", col("count")).otherwise(0)).alias("adicoes_ao_carrinho"),
        sum(when(col("acao")=="compra", col("count")).otherwise(0)).alias("compras"),
        sum(when(col("acao")=="avaliacao", col("count")).otherwise(0)).alias("avaliacoes")        
    )

produtos_baixo_estoque = df_estoque.filter(col("quantidade") < 100)

#%% 5. Manipular os dados
vendas_estoque = resumo_vendas.join(df_estoque, resumo_vendas.id_produto == df_estoque.id_produto)

mais_vendidos_baixo_estoque = vendas_estoque.filter(col("quantidade") < 100) \
    .orderBy(col("quantidade_total_vendida").desc()) \
    .limit(5)

produtos_top = resumo_vendas.orderBy(col("quantidade_total_vendida").desc()).limit(5)
comportamento_produtos_top = resumo_comportamento_cliente.join(produtos_top,
                                                               resumo_comportamento_cliente.id_produto)

taxa_conversao = resumo_comportamento_cliente.withColumn(
    "taxa_conversao",
    col("compras") / (col("visualizacoes") + 0.1)
)

print("Top 5 produtos mais vendidos com baixo estoque:")
mais_vendidos_baixo_estoque.show()

print("\nComportamento do cliente para os produtos mais vendidos:")
comportamento_produtos_top.show()

print("\nTaxa de conversão por produto:")
taxa_conversao.orderBy(col("taxa_conversao").desc()).show()


mais_vendidos_baixo_estoque.write.csv("mais_vendidos_baixo_estoque.csv", header=True)
comportamento_produtos_top.write.csv("comportamento_produtos_top.csv", header=True)
taxa_conversao.write.csv("taxa_conversao.csv", header=True)