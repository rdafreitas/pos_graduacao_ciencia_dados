#%% 1. Biblioteca + Dataset
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

#%% 2. Modelo de Rede Neural
neural_model = MLPClassifier(hidden_layer_sizes=(10, 5), max_iter=1000)
neural_model.fit(X_train, y_train)

#%% 4. Avaliação do Modelo
predictions = neural_model.predict(X_test)

#%% 5. Matriz de Confusão
conf_matrix = confusion_matrix(y_test, predictions)
print("Matriz de Confusão:\n", conf_matrix)

#%% 6. Relatório de Classificação
class_report = classification_report(y_test, predictions)
print("Relatório de Classificação:\n", class_report)

#%% 7. Visualização da Rede Neural
import matplotlib.pyplot as plt
import numpy as np

layer_sizes = 
    [X_train.shape[1]] + 
    list(neural_model.hidden_layer_sizes) +
    [y_train.max() + 1]

def draw_neural_net(ax, left, right, bottom, top, layer_sizes):
    '''
    Desenha um diagrama básico de rede neural.
    '''
    v_spacing = (top - bottom)/float(max(layer_sizes))
    h_spacing = (right - left)/float(len(layer_sizes) - 1)

    for n, layer_size in enumerate(layer_sizes):
        layer_top = v_spacing*(layer_size - 1)/2. + (top + bottom)/2.
        for m in range(layer_size):
                                     

plt.title("Árvore de Decisão para o Dataset Iris")
plt.show()