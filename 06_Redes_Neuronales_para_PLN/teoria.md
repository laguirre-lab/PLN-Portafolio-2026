# Redes neuronales para PLN

Una capa densa calcula $h=\phi(Wx+b)$. Para clasificación, softmax convierte logits en probabilidades $p_i=e^{z_i}/\sum_j e^{z_j}$. La entropía cruzada es $-\sum_i y_i\log p_i$. En una CNN un filtro de ancho $k$ comparte parámetros a lo largo de la secuencia: $h_t=\phi(b+\sum_{j=0}^{k-1}W_j x_{t+j})$. Una RNN mantiene un estado $h_t=\phi(W_x x_t+W_h h_{t-1}+b)$. La propagación temporal multiplica Jacobianos sucesivos, lo cual puede causar gradientes que se desvanecen o explotan.

Las capas densas sobre BoW ignoran orden, las CNN capturan patrones locales y las RNN pueden incorporar contexto anterior. Su rendimiento depende de datos, regularización y evaluación independiente. El experimento complementario usa un perceptrón multicapa de scikit-learn; los cuadernos originales deberán aportar las prácticas Keras/TensorFlow.

## Referencia

- [Recurso complementario](https://www.tensorflow.org/guide/keras)
