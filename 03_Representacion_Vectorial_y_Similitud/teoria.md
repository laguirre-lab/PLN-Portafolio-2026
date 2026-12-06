# Representación vectorial y similitud

Sea $V$ el vocabulario. BoW representa un documento mediante $x\in\mathbb R^{|V|}$, donde $x_j$ cuenta el término $j$. Los n-gramas conservan orden local. Con $N$ documentos y frecuencia documental $df_j$, scikit-learn utiliza por defecto $idf_j=1+\log((1+N)/(1+df_j))$ y normalización L2. El coseno es $x^Ty/(\|x\|_2\|y\|_2)$ para vectores no nulos. Por Cauchy-Schwarz su valor absoluto no excede uno. Para vectores unitarios $\|x-y\|_2^2=2-2x^Ty$.

Jaccard compara conjuntos mediante $|A\cap B|/|A\cup B|$ cuando la unión no es vacía. Levenshtein es el mínimo número de inserciones, borrados y sustituciones de costo unitario para transformar una cadena en otra; se obtiene mediante programación dinámica. BoW pierde orden y TF-IDF no captura por sí solo sinonimia.

## Referencia

- [Recurso complementario](https://scikit-learn.org/stable/modules/feature_extraction.html)
