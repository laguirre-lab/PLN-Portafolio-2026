# Reducción dimensional: SVD y LSA

[Desarrollo teórico](teoria.md) · [Experimento complementario](experimento.ipynb) · [Recurso](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.TruncatedSVD.html)

![Infografía de Reducción dimensional: SVD y LSA](infografia.png)

## Interpretación de resultados

En el experimento se observa que el error de reconstrucción disminuye conforme aumenta la cantidad de componentes utilizadas.

Para k = 1 se obtuvo un error aproximado de 1.6176, mientras que para k = 2 disminuyó a 1.1106 y para k = 3 a 0.7853. Finalmente, al utilizar las cuatro componentes, el error fue prácticamente cero.

Esto muestra que podemos aproximar una matriz utilizando una cantidad menor de componentes, aunque se pierde parte de la información original.

## Observaciones personales

Este módulo me pareció interesante por su relación con el álgebra lineal, especialmente con la descomposición en valores singulares y la aproximación de matrices.

Una ventaja de LSA es que permite representar documentos en espacios de menor dimensión y visualizar posibles relaciones entre ellos.

Sin embargo, existe un equilibrio entre reducir la dimensión y conservar suficiente información del texto original.


## Cuadernos originales del curso

- [01 lsa visualizacion](01_lsa_visualizacion.ipynb): SVD truncada sobre bolsas de palabras y representación visual de temas.
- [02 lsa tres dimensiones](02_lsa_tres_dimensiones.ipynb): Proyección de documentos mediante SVD y visualización tridimensional.
- [03 error reconstruccion](03_error_reconstruccion.ipynb): Error relativo de reconstrucción por rango y filtrado de stopwords.
- [04 comparacion lsa pca](04_comparacion_lsa_pca.ipynb): Comparación de proyecciones LSA y PCA usando TF-IDF.
