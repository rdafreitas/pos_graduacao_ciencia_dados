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
#%% 4.1. Boxplot
plt.figure(figsize=(15, 10))
for i, feature in enumerate(iris.feature_names):
    plt.subplot(2, 2, i+1)
    sns.boxplot(x='species', y=feature, data=iris_df)
plt.suptitle('Boxplots das Características por Espécie')
plt.show()

#%% 4.2. Pairplot - Mapeamento de cor por espécie
sns.pairplot(iris_df, hue='species')
plt.suptitle('Pairplot das Características com Mapeamento de Cor por Espécie')
plt.show()

#%% 4.3. Mapa de calor - Correlação entre características
plt.figure(figsize=(8, 6))
sns.heatmap(iris_df.corr(), annot=True, cmap='coolware')
plt.title('Mapa de Calor da Correlação entre Características')
plt.show()

#5. Treinamento do Dataset Iris (não indicado = usando categorias)
#%% 5.1. Importando o Dataset (refazendo para não rodar acima)
from sklearn.datasets import load_iris
iris = load_iris()

#%% 5.2. Pré-processamento: Divisão em treino e teste
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.3)

#%% 5.3. Regressão Linear
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)

#%% 5.4. Visualização do ML
import matplotlib.pyplot as plt

# Visual de Dispersão 
predictions = model.predict(X_test)
plt.scatter(y_test, predictions)
plt.xlabel("Valores Reais")
plt.ylabel("Predições")
plt.title("Regressão Linear - Predições vs Realidade")
plt.show()

#%% 5.5 Ajuste da Regressão Linear usando números)
import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.linear_model import LinearRegression
import numpy as np

#%% 5.5.1. Tratamento do Dataset para o Treinamento
iris = datasets.load_iris()
X = iris.data[:, 0]
Y = iris.data[:, 1]
X = X.reshape(-1, 1) #Redimensionar X para 2D (necessário para scikit-learn)

#%% 5.5.2. Visualização do Treinamento
plt.scatter(X, Y, color='blue')
plt.plot(X, Y_fit, color='red', linewidth=2)
plt.xlabel('Sepal length (cm)')
plt.yabel('Sepal width (cm)')
plt.title('Regressão Linear - Sepal Length vs Sepal Width')
plt.show()


