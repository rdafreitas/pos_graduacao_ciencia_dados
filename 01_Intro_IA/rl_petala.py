#%% 1.Bibliotecas
import pandas as pd #add dados
import matplotlib as plt #estatística descritiva
import seaborn as sns #estatística descritiva
from sklearn.datasets import load_iris

#%% 2.Carregar o dataset Iris
iris = load_iris() #guarda o dataset
iris_df = pd.DataFrame(iris.data, columns=iris.feature_names) #Separa os dados do cabeçalho
iris_df['species'] = pd.Categorical.from_codes(iris.target, iris.target_names) #Mudar dados numéricos em categorias e cria uma coluna de Species

print("Primeiras linhas do dataset:")
print(iris_df.head())

#3. Análise dos Dados
#%% 3.1. Estatísticas Descritivas
print("\nEstatísticas Descritivas:")
print(iris_df.describe())

#%% 3.2. Contagem de cada espécie
print("\nContagem de cada espécie:")
print(iris_df['species'].value_counts())

#4. Visualização dos Dados

#%% 
