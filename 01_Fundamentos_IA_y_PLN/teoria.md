# Fundamentos de IA y PLN

Un lenguaje formal es un subconjunto $L\subseteq\Sigma^*$ de cadenas sobre un alfabeto. Un autómata finito determinista es la quíntupla $(Q,\Sigma,\delta,q_0,F)$; acepta una cadena si $\delta^*(q_0,w)\in F$. Por ejemplo, reconocer una cantidad par de unos requiere dos estados: cada uno representa la paridad acumulada. Por inducción, después de leer cualquier prefijo el estado coincide con su paridad: leer cero la conserva y leer uno la invierte.

Los lenguajes naturales presentan ambigüedad léxica y sintáctica: una misma secuencia puede admitir interpretaciones distintas. El test de Turing evalúa comportamiento conversacional, mientras que la habitación china cuestiona si manipular símbolos implica comprenderlos. Ninguna de estas ideas por sí sola mide exactitud semántica. Los autómatas son útiles para patrones regulares, pero tienen memoria finita y no reconocen dependencias arbitrariamente anidadas.

## Referencia

- [Recurso complementario](https://plato.stanford.edu/entries/chinese-room/)
