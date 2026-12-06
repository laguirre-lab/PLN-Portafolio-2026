# Preprocesamiento y morfología

La tokenización transforma una cadena en una secuencia de unidades. La normalización puede verse como una función $g:V\to W$. Definimos $u\sim v$ si $g(u)=g(v)$. Esta relación es reflexiva, simétrica y transitiva por las propiedades de la igualdad, y por tanto induce una partición de $V$ en clases de equivalencia. El stemming reduce formas mediante reglas heurísticas; la lematización busca formas canónicas con información lingüística. El POS tagging asigna categorías gramaticales según el contexto.

Si $S$ es un conjunto de stopwords, el filtrado retiene los tokens que no pertenecen a $S$ y conserva el orden. Eliminar negaciones puede invertir el significado; conviene evaluar el preprocesamiento según la tarea. La normalización reduce dimensionalidad, pero puede eliminar distinciones útiles.

## Referencia

- [Recurso complementario](https://spacy.io/usage/linguistic-features)
