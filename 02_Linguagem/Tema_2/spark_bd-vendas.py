#%% 1. Biblioteca e Spark Session
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Processamento de Dados da Empresa") \
    .getOrCreate()

#%% 2. Carregando os Dados
vendas_df = spark.read.csv("/folder/vendas/*.csv", header=True, inferSchema=True)

clientes_df = spark.read.format("mongo").option("uri", "mongodb://localhost:27017/db.clientes").load()

#%% 3. Manipulação dos dados
from pyspark.sql.functions import sum, avg

vendas_aggregadas = vendas_df.groupBy("produto_id").agg(
    sum("quantidade").alias("quantidade_total"),
    sum("valor").alias("valor_total"),
    avg("valor").alias("valor_medio")
)

vendas_aggregadas.show()

#%% 4. Trabalhando com dados em Tempo Real
vendas_stream_df = spark.readStream.format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "vendas_topic") \
    .load()

vendas_stream_df = vendas_stream_df.selectExpr("CAST(value AS STRING)").alias("value")
vendas_stream_df = vendas_stream_df.selectExpr("split(value, ',')[0] as produto_id",
                                               "split(value, ',')[1] as quantidade",
                                               "split(value, ',')[2] as valor")


#%% 5. Manipulação dos dados - Em tempo real
vendas_aggregadas_stream = vendas_stream_df.groupBy(
    window("timestamp", "1 minute"),
    "produto_id".
).agg(
    sum("quantidade").alias("quantidade_total"),
    sum("valor").alias("valor_total")
)

query = vendas_aggregadas_stream.writeStream \
    .outputMode("complete") \
    .format("console") \
    .start()

query.awaitTermination()