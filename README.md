# Portafolio de Procesamiento de Lenguaje Natural

**Autor:** Leonardo Aguirre Duran  
**Curso:** Procesamiento de Lenguaje Natural  
**Periodo:** agosto–diciembre de 2026

Este repositorio reúne fundamentos matemáticos, experimentos complementarios y material visual de PLN. El objetivo es relacionar álgebra lineal, probabilidad y computación con el análisis de texto.

## Índice

1. [Fundamentos de IA y PLN](01_Fundamentos_IA_y_PLN/README.md) — [Teoría](01_Fundamentos_IA_y_PLN/teoria.md) · [Notebook](01_Fundamentos_IA_y_PLN/experimento.ipynb) · [Infografía](01_Fundamentos_IA_y_PLN/infografia.png)
2. [Preprocesamiento y morfología](02_Preprocesamiento_y_Morfologia/README.md) — [Teoría](02_Preprocesamiento_y_Morfologia/teoria.md) · [Notebook](02_Preprocesamiento_y_Morfologia/experimento.ipynb) · [Infografía](02_Preprocesamiento_y_Morfologia/infografia.png)
3. [Representación vectorial y similitud](03_Representacion_Vectorial_y_Similitud/README.md) — [Teoría](03_Representacion_Vectorial_y_Similitud/teoria.md) · [Notebook](03_Representacion_Vectorial_y_Similitud/experimento.ipynb) · [Infografía](03_Representacion_Vectorial_y_Similitud/infografia.png)
4. [Modelos probabilísticos y sentimiento](04_Modelos_Probabilisticos_y_Sentimiento/README.md) — [Teoría](04_Modelos_Probabilisticos_y_Sentimiento/teoria.md) · [Notebook](04_Modelos_Probabilisticos_y_Sentimiento/experimento.ipynb) · [Infografía](04_Modelos_Probabilisticos_y_Sentimiento/infografia.png)
5. [Reducción dimensional: SVD y LSA](05_Reduccion_Dimensionalidad_SVD_y_LSA/README.md) — [Teoría](05_Reduccion_Dimensionalidad_SVD_y_LSA/teoria.md) · [Notebook](05_Reduccion_Dimensionalidad_SVD_y_LSA/experimento.ipynb) · [Infografía](05_Reduccion_Dimensionalidad_SVD_y_LSA/infografia.png)
6. [Redes neuronales para PLN](06_Redes_Neuronales_para_PLN/README.md) — [Teoría](06_Redes_Neuronales_para_PLN/teoria.md) · [Notebook](06_Redes_Neuronales_para_PLN/experimento.ipynb) · [Infografía](06_Redes_Neuronales_para_PLN/infografia.png)

## Instalación local (Windows / PowerShell)

Clona tu repositorio público con `git clone URL_DEL_REPOSITORIO` y entra a su carpeta. Se recomienda Python 3.11 o 3.12.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m jupyter lab
```

En Colab, abre los archivos `.ipynb` mediante Archivo > Subir notebook. Los ejemplos complementarios contienen sus propios datos. Para las prácticas originales, consulta el informe de validación y la guía de recursos.

## Referencias

- Jurafsky y Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/).
- Manning, Raghavan y Schütze, [Introduction to Information Retrieval](https://nlp.stanford.edu/IR-book/).
- [Documentación de scikit-learn](https://scikit-learn.org/stable/).
- [spaCy](https://spacy.io/usage).
- [TensorFlow](https://www.tensorflow.org/).

## Cuadernos originales (16)

### Fundamentos IA y PLN

- [01 chatbot expresiones regulares](01_Fundamentos_IA_y_PLN/01_chatbot_expresiones_regulares.ipynb)
- [02 reglas y tokenizacion](01_Fundamentos_IA_y_PLN/02_reglas_y_tokenizacion.ipynb)

### Preprocesamiento y Morfologia

- [01 tokenizacion y pos](02_Preprocesamiento_y_Morfologia/01_tokenizacion_y_pos.ipynb)

### Representacion Vectorial y Similitud

- [01 one hot](03_Representacion_Vectorial_y_Similitud/01_one_hot.ipynb)
- [02 bolsa de palabras](03_Representacion_Vectorial_y_Similitud/02_bolsa_de_palabras.ipynb)
- [03 embeddings y similitud](03_Representacion_Vectorial_y_Similitud/03_embeddings_y_similitud.ipynb)
- [04 sinonimos y similitud](03_Representacion_Vectorial_y_Similitud/04_sinonimos_y_similitud.ipynb)

### Modelos Probabilisticos y Sentimiento

- [01 naive bayes resenas](04_Modelos_Probabilisticos_y_Sentimiento/01_naive_bayes_resenas.ipynb)
- [02 calaveritas naive bayes](04_Modelos_Probabilisticos_y_Sentimiento/02_calaveritas_naive_bayes.ipynb)

### Reduccion Dimensionalidad SVD y LSA

- [01 lsa visualizacion](05_Reduccion_Dimensionalidad_SVD_y_LSA/01_lsa_visualizacion.ipynb)
- [02 lsa tres dimensiones](05_Reduccion_Dimensionalidad_SVD_y_LSA/02_lsa_tres_dimensiones.ipynb)
- [03 error reconstruccion](05_Reduccion_Dimensionalidad_SVD_y_LSA/03_error_reconstruccion.ipynb)
- [04 comparacion lsa pca](05_Reduccion_Dimensionalidad_SVD_y_LSA/04_comparacion_lsa_pca.ipynb)

### Redes Neuronales para PLN

- [01 perceptron y mlp](06_Redes_Neuronales_para_PLN/01_perceptron_y_mlp.ipynb)
- [02 cnn sentimiento](06_Redes_Neuronales_para_PLN/02_cnn_sentimiento.ipynb)
- [03 transformers calaveritas](06_Redes_Neuronales_para_PLN/03_transformers_calaveritas.ipynb)

## Créditos y estado

Material de clase recuperado de los 16 cuadernos proporcionados. Material complementario y organización con apoyo de ChatGPT; revisar, adaptar y acreditar antes de entregar. Los cuadernos originales conservan sus salidas y no se han reejecutado íntegramente. Consultar [informe de validación](VALIDACION.md) y [recursos](recursos/README.md).

## Corpus recuperados

Consulta [procedencia y datos](recursos/datos/README.md) antes de publicar.

## Entorno de ejecución y reproducibilidad

El proyecto fue validado en Windows mediante
Visual Studio Code y Python 3.12.14.

Se utilizaron dos entornos virtuales:

- .venv312: procesamiento de texto, modelos
  probabilísticos, representación vectorial y LSA.
- .venv_tf: redes neuronales con TensorFlow 2.19.1.

Las versiones instaladas se encuentran en:

- [Dependencias generales](requirements-general.txt)
- [Dependencias de TensorFlow](requirements-tensorflow.txt)

Para instalar el modelo de inglés de spaCy:

    python -m spacy download en_core_web_sm

Los 22 notebooks fueron ejecutados correctamente.