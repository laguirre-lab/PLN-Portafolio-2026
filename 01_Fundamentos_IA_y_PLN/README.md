# Fundamentos de IA y PLN

[Desarrollo teórico](teoria.md) · [Experimento complementario](experimento.ipynb) · [Recurso](https://plato.stanford.edu/entries/chinese-room/)

![Infografía de Fundamentos de IA y PLN](infografia.png)

## Interpretación de resultados

En el experimento se observa que las cadenas 101 y 1001 son aceptadas porque contienen una cantidad par de unos, mientras que la cadena 111 es rechazada porque contiene una cantidad impar.

El estado del autómata cambia cada vez que aparece un uno y permanece igual cuando aparece un cero. Por lo tanto, no es necesario almacenar toda la cadena para determinar si cumple la condición.

## Observaciones personales

Me parece interesante cómo podemos representar un problema mediante estados y transiciones sin necesidad de utilizar modelos complejos de inteligencia artificial.

Esto también permite entender cómo funcionan algunos sistemas basados en reglas y expresiones regulares, aunque su capacidad para interpretar el lenguaje es limitada.


## Cuadernos originales del curso

- [01 chatbot expresiones regulares](01_chatbot_expresiones_regulares.ipynb): Reconocimiento de saludos con expresiones regulares y reglas de respuesta.
- [02 reglas y tokenizacion](02_reglas_y_tokenizacion.ipynb): Expresiones regulares, segmentación y etiquetado con NLTK y spaCy.
