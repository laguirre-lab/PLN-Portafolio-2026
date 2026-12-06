# Revisión de cuadernos

Se validó la estructura JSON/nbformat de los 16 originales. No se certifica la ejecución completa: se conservan las salidas anteriores, incluidos errores históricos. Las celdas sin contador pueden tener salidas guardadas.

| Cuaderno original | Celdas con salida | Sin contador | Error guardado | Pendiente |
|---|---:|---:|---|---|
| Leonardo_Aguirre_Duran.ipynb | 3 | 5 | Ninguno guardado | Probar entradas interactivas y comparar falsos positivos. |
| PLN_01.ipynb | 3 | 24 | FileNotFoundError | Falta texto_creacion_experiencia.txt; requiere modelos spaCy y entrada interactiva. |
| Actividad_02.ipynb | 2 | 0 | Ninguno guardado | Se añadió import nltk antes de las descargas; instalar en_core_web_sm. |
| PLN_19/08/26.ipynb | 7 | 7 | Ninguno guardado | split separa por espacios en blanco, no elimina puntuación. |
| Tarea_02.ipynb | 1 | 0 | Ninguno guardado | Falta mi_documento.txt. |
| 28/09/26.ipynb | 7 | 0 | Ninguno guardado | Descarga GloVe mediante gensim; requiere internet. |
| Copia de Tarea1_p2.ipynb | 2 | 0 | Ninguno guardado | Requiere es_core_news_md. |
| 31/08/26.ipynb | 10 | 0 | Ninguno guardado | Requiere corpus movie_reviews y descarga UCI; distinguir evaluación de entrenamiento y prueba. |
| Untitled10.ipynb | 2 | 0 | Ninguno guardado | Corpus pequeño; no confundir plantillas con un modelo generativo neuronal. |
| 05/10/26.ipynb | 9 | 0 | Ninguno guardado | Interpretar los ejes por sus pesos, no como etiquetas garantizadas. |
| Untitled9.ipynb | 3 | 0 | Ninguno guardado | El signo de los componentes puede cambiar sin alterar la geometría. |
| 14/10/26.ipynb | 3 | 1 | KeyboardInterrupt | Faltan pln_19_10_26 1.txt y pln_19_10_26 2.txt; carga interactiva de Colab interrumpida. |
| tarea2p2_pln.ipynb | 1 | 0 | Ninguno guardado | Faltan texto_1.txt y texto_2.txt; el código vuelve a asignar corpus al último texto, revisar intención. |
| clase_01 redes neuronales.ipynb | 21 | 24 | Ninguno guardado | Requiere TensorFlow y descarga UCI; revisar si model.fit debía ser model1.fit en el último bloque. |
| Copia_de_11_11_2026.ipynb | 8 | 9 | Ninguno guardado | Requiere descarga IMDB y entrenamiento; no hay salidas ejecutadas verificadas. |
| 9/11/2026.ipynb | 1 | 1 | Ninguno guardado | Requiere descargar Qwen 2.5 3B y memoria suficiente; ejecutar preferentemente en Colab con GPU. |

Los seis experimentos complementarios son independientes de las prácticas originales.

## Actualización de datos

Se incorporaron seis corpus (cuatro aportados, uno recuperado de una salida y uno alternativo). Las rutas se adaptaron y se corrigieron errores tipográficos del análisis LSA y la reasignación del corpus en LSA/PCA. Los estados anteriores son históricos. No se ha validado la ejecución completa de los 16 originales. Consultar recursos/datos/README.md para procedencia y permisos.

## Resultados finales de validación

Fecha: 5 de diciembre de 2026.

Se realizó la ejecución de los notebooks mediante
un script de automatización desarrollado en Python.

- Notebooks originales: 16
- Notebooks complementarios: 6
- Total de notebooks: 22
- Ejecutados correctamente: 22
- Errores finales: 0

### Correcciones realizadas

- Adaptación de las rutas de archivos.
- Sustitución de entradas interactivas por ejemplos.
- Corrección de tipos de datos en Pandas.
- Instalación del modelo en_core_web_sm de spaCy.
- Uso de TensorFlow 2.19.1 en un entorno independiente.

Todos los notebooks fueron ejecutados desde Visual
Studio Code utilizando Python 3.12 y dos entornos
virtuales independientes.

## Validación final

Fecha: 5 de diciembre de 2026.

Se ejecutaron los 22 notebooks desde Visual Studio Code
utilizando Python 3.12.14.

| Resultado | Cantidad |
|---|---:|
| Notebooks originales | 16 |
| Experimentos adicionales | 6 |
| Ejecuciones correctas | 22 |
| Errores finales | 0 |

Se utilizaron dos entornos virtuales independientes
para resolver problemas de compatibilidad.

Las redes neuronales se ejecutaron con TensorFlow 2.19.1.