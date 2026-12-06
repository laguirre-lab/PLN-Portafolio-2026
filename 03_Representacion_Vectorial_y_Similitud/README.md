# Representación vectorial y similitud

[Desarrollo teórico](teoria.md) · [Experimento complementario](experimento.ipynb) · [Recurso](https://scikit-learn.org/stable/modules/feature_extraction.html)

![Infografía de Representación vectorial y similitud](infografia.png)

## Interpretación de resultados

Al utilizar unigramas, cada palabra se considera de manera individual, mientras que con los bigramas también se toman en cuenta combinaciones de dos palabras consecutivas.

Esto modifica la dimensión de los vectores y puede cambiar los valores de la matriz de similitud entre los documentos.

## Observaciones personales

Me parece interesante cómo podemos utilizar conceptos de álgebra lineal para comparar textos mediante vectores y productos internos.

Una ventaja de los bigramas es que permiten considerar parcialmente el orden de las palabras. Sin embargo, al aumentar el tamaño del vocabulario, también puede aumentar el costo computacional.

Esto muestra que la manera en que representamos matemáticamente un texto influye en cómo medimos su similitud con otros documentos.
## Cuadernos originales del curso

- [01 one hot](01_one_hot.ipynb): Construcción del vocabulario y codificación one-hot.
- [02 bolsa de palabras](02_bolsa_de_palabras.ipynb): Conteo de tokens y representación de documentos mediante bolsas de palabras.
- [03 embeddings y similitud](03_embeddings_y_similitud.ipynb): Comparación de GloVe, TF-IDF y similitud en espacios latentes.
- [04 sinonimos y similitud](04_sinonimos_y_similitud.ipynb): Efecto del léxico y los sinónimos sobre la similitud documental.
