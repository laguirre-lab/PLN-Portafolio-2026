# Recursos y datos

## Archivos originales aún necesarios

Subir a `/content/` en Colab los siguientes archivos (no se incluyen sustitutos artificiales):

- `texto_creacion_experiencia.txt`
- `mi_documento.txt`
- `pln_19_10_26 1.txt` y `pln_19_10_26 2.txt`
- `texto_1.txt` y `texto_2.txt`

En VS Code, ajustar las rutas `/content/` a rutas locales. No publicar textos sin autorización.

## Modelos y corpus descargables

```bash
python -m spacy download en_core_web_sm
python -m spacy download es_core_news_sm
python -m spacy download es_core_news_md
python -m nltk.downloader punkt punkt_tab stopwords movie_reviews
```

- [Gensim data](https://github.com/piskvorky/gensim-data): GloVe wiki gigaword 100.
- [UCI Machine Learning Repository](https://archive.ics.uci.edu/): conjuntos Iris y Recipe Reviews.
- [IMDB Keras](https://keras.io/api/datasets/imdb/): reseñas codificadas.
- [Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct): modelo generativo; usar GPU cuando sea posible.

Las prácticas que usan `google.colab` deben ejecutarse allí o adaptar las llamadas de carga de archivos.
