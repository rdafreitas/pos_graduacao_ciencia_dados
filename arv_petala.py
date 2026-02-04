#%% 1. Biblioteca + Dataset
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

iris = load_iris

#%% 2. Pré-processamento: Divisão em treino e teste
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.3)

#%% 3. Modelo de Árvore de Decisão
from sklearn.tree import DecisionTreeClassifier
tree_model = DecisionTreeClassifier()
tree_model.fit(X_train, y_train)

#%% 4. Avaliação do Modelo
predictions = tree_model.predict(X_test)

#%% 5. Matriz de Confusão
conf_matrix = confusion_matrix(y_test, predictions)
print("Matriz de Confusão:\n", conf_matrix)

#%% 6. Relatório de Classificação
class_report = classification_report(y_test, predictions)
print("Relatório de Classificação:\n", class_report)

#%% 7. Visualização da Árvore
from sklearn import tree

plt.figure(figsize=(20, 10))
tree.plot_tree(
    tree_model,
    feature_names=iris.feature_names,
    class_names=iris.target_names,
    filled=True,
    rounded=True,
    fontsize=12
)
plt.title("Árvore de Decisão para o Dataset Iris")
plt.show()
