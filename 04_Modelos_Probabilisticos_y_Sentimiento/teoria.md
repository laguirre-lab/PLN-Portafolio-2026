# Modelos probabilísticos y sentimiento

Por Bayes, $P(c\mid x)=P(x\mid c)P(c)/P(x)$. Naive Bayes multinomial aproxima la evidencia de un documento con el producto de probabilidades de los términos condicionado a la clase. Para conteos $x_j$ la regla de decisión es $\arg\max_c[\log P(c)+\sum_j x_j\log\theta_{cj}]$. El suavizado de Laplace define $\theta_{cj}=(N_{cj}+1)/(\sum_k N_{ck}+|V|)$. Al sumar sobre todos los términos se obtiene exactamente uno; además ninguna palabra del vocabulario tiene probabilidad cero.

La hipótesis de independencia condicional simplifica el cálculo, pero no representa bien frases como «no es bueno». La exactitud debe evaluarse con datos separados del entrenamiento; con muestras pequeñas no permite generalizar.

## Referencia

- [Recurso complementario](https://scikit-learn.org/stable/modules/naive_bayes.html)
