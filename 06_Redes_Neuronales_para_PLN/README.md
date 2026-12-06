# Redes neuronales para PLN

[Desarrollo teórico](teoria.md) · [Experimento complementario](experimento.ipynb) · [Recurso](https://www.tensorflow.org/guide/keras)

![Infografía de Redes neuronales para PLN](infografia.png)

## Interpretación de resultados

En el experimento se compararon dos redes neuronales con una capa oculta de cuatro y ocho neuronas, respectivamente.

La red de cuatro neuronas clasificó tanto la palabra perro como la expresión matriz vector dentro de la categoría matemática. En cambio, la red de ocho neuronas clasificó perro dentro de la categoría animal y matriz vector dentro de la categoría matemática.

Esto muestra que modificar la arquitectura de una red neuronal puede cambiar sus predicciones, incluso utilizando los mismos datos de entrenamiento.

## Observaciones personales

Me parece interesante cómo las redes neuronales utilizan operaciones matriciales, pesos y funciones de activación para aprender patrones.

Sin embargo, aumentar la cantidad de neuronas no garantiza que el modelo sea mejor. También existe el riesgo de sobreajuste, especialmente cuando se trabaja con pocos datos.

En este caso, el corpus es demasiado pequeño para determinar cuál de las dos redes tiene una mejor capacidad de generalización.


## Cuadernos originales del curso

- [01 perceptron y mlp](01_perceptron_y_mlp.ipynb): Perceptrón, entrenamiento de pesos y redes densas con Keras.
- [02 cnn sentimiento](02_cnn_sentimiento.ipynb): Convolución 1D, pooling, embedding y clasificación de reseñas IMDB.
- [03 transformers calaveritas](03_transformers_calaveritas.ipynb): Generación de texto con Qwen y diseño de prompts.
