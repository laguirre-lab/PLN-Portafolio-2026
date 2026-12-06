# Reducción dimensional: SVD y LSA

Para una matriz documento-término $A\in\mathbb R^{m\times n}$, la SVD compacta es $A=U\Sigma V^T$, con columnas ortonormales en $U,V$ y valores singulares ordenados. LSA aproxima el espacio semántico con $A_k=U_k\Sigma_kV_k^T$. El teorema de Eckart-Young garantiza que esta aproximación minimiza el error Frobenius entre matrices de rango a lo sumo $k$. En particular $\|A-A_k\|_F^2=\sum_{j>k}\sigma_j^2$, porque los productos externos de vectores singulares son ortonormales bajo el producto de Frobenius.

Las coordenadas de documentos son $AV_k=U_k\Sigma_k$. A diferencia de PCA, LSA usualmente no centra la matriz TF-IDF. Reducir el rango puede quitar ruido, pero también eliminar señales semánticas raras.

## Referencia

- [Recurso complementario](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.TruncatedSVD.html)
