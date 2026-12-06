# Preprocesamiento y morfología

[Desarrollo teórico](teoria.md) · [Experimento complementario](experimento.ipynb) · [Recurso](https://spacy.io/usage/linguistic-features)

![Infografía de Preprocesamiento y morfología](infografia.png)

## Interpretación de resultados

En el experimento se utilizaron dos oraciones relacionadas con gatos. Después de realizar el preprocesamiento, palabras como gatos y gato se representaron de la misma manera, al igual que comen y come, que se transformaron en comer.

Sin embargo, se conservó la palabra "no", ya que eliminarla provocaría que ambas oraciones tuvieran la misma representación, a pesar de tener significados diferentes.

## Observaciones personales

El preprocesamiento permite reducir la cantidad de palabras distintas dentro de un texto y facilita su representación matemática.

Considero importante no eliminar palabras únicamente por su frecuencia, ya que algunas pueden cambiar completamente el significado de una oración. Además, la normalización manual utilizada en este ejemplo es útil para entender el procedimiento, pero no sustituye a un lematizador general.

## Cuadernos originales del curso

- [01 tokenizacion y pos](01_tokenizacion_y_pos.ipynb): Segmentación de oraciones y etiquetas POS en inglés.
