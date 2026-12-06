# Modelos probabilísticos y sentimiento

[Desarrollo teórico](teoria.md) · [Experimento complementario](experimento.ipynb) · [Recurso](https://scikit-learn.org/stable/modules/naive_bayes.html)

![Infografía de Modelos probabilísticos y sentimiento](infografia.png)

## Interpretación de resultados

Naive Bayes permite clasificar textos a partir de las probabilidades asociadas a las palabras que contienen. Al incluir bigramas, también se consideran combinaciones de palabras consecutivas, lo que puede modificar la probabilidad asignada a cada clase.

Debido a que el corpus utilizado en el experimento es pequeño, no podemos concluir que el modelo tenga un buen desempeño con textos desconocidos.

## Observaciones personales

Me parece interesante cómo podemos utilizar la probabilidad condicional para resolver un problema de clasificación de textos.

Una limitación de Naive Bayes es que supone independencia condicional entre las características, aunque en el lenguaje las palabras suelen estar relacionadas entre sí. El uso de bigramas permite incorporar parcialmente estas relaciones, aunque no elimina dicha suposición.

## Cuadernos originales del curso

- [01 naive bayes resenas](01_naive_bayes_resenas.ipynb): Clasificación de reseñas con Naive Bayes y exploración de datos UCI.
- [02 calaveritas naive bayes](02_calaveritas_naive_bayes.ipynb): Clasificación de contexto con Naive Bayes y generación de versos por plantillas.
