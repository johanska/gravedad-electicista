# Gravedad electicista — laboratorio de campos biestables

**Johan Bedoya · Catedral Research**  
Investigación independiente · Física matemática  
Versión 0.1.0 · ejemplo reproducible

Investigo bajo qué condiciones una región ordenada de un campo puede seguir existiendo al retirar la fuente que la produjo. Comparo la persistencia de dominios en una y dos dimensiones y la relación entre la dinámica local y las propiedades globales del medio. Este laboratorio introduce un control reproducible del modelo mínimo de campo escalar.

*English abstract:* This independent numerical example compares the finite-time persistence of positive domains in one and two spatial dimensions after removing the source, using a conventional scalar bistable-field equation with periodic boundaries. It is an illustrative test, not a cosmological or gravitational prediction.

## Modelo

En unidades normalizadas estudio la ecuación de Allen–Cahn
`∂t ψ = D Δψ + ψ − ψ³` con D positivo, en una caja periódica. Preparo un perfil inicial suave de fase positiva incrustado en un fondo negativo y evoluciono sin fuente. El código usa diferencias centradas y Euler explícito. Mido anchura o área positiva, valor central y energía discreta.

La energía convencional asociada al campo (en estas unidades) es

$$
E[\psi]=\int_{\mathcal D}\left(\frac D2|\nabla\psi|^2+\frac{(\psi^2-1)^2}{4}\right)\,d^dx.
$$

Para una solución suave con condiciones periódicas y sin fuente, la integración por partes da $\delta E/\delta\psi=-D\Delta\psi+\psi^3-\psi$. Así, $\partial_t\psi=-\delta E/\delta\psi$ y

$$
\frac{dE}{dt}=-\int_{\mathcal D}|\partial_t\psi|^2\,d^dx\le 0.
$$

Esta identidad continua presupone el modelo y las condiciones declaradas; no garantiza que cualquier discretización conserve el descenso de energía. La compruebo numéricamente en los instantes muestreados, no como una demostración del esquema discreto.

El modelo es didáctico; no es la implementación original de mis investigaciones, una teoría de gravedad completa, una simulación cosmológica ni una predicción observacional. He separado el ejemplo de cualquier arquitectura interna.

## Ejecutar

Se necesita Python 3 y NumPy. Verifiqué la ejecución local con NumPy 2.3.5. Desde esta carpeta:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python medio_biestable.py
python -m unittest -v
```

El programa crea `resultados/medidas.csv` y `resultados/trayectorias.json`. Para comparar con malla más fina:
```bash
python medio_biestable.py --n 121 --dt 0.01 --out refinado
```

Los valores son adimensionales. Los controles incluidos comprueban casos simples y un horizonte finito, no una prueba formal ni una garantía de estabilidad general.

## Resultado de referencia

| Malla | Medida 1D inicial → final | Área 2D inicial → final |
|---|---:|---:|
| 81 puntos por eje | 10,3704 → 10,3704 | 79,2562 → 0 |
| 121 puntos por eje | 10,2479 → 10,2479 | 78,3553 → 0 |

Ambas corridas hasta t=30. La energía discreta muestreada fue no creciente en las dos mallas. No concluyo persistencia infinita ni convergencia rigurosa. La medida positiva se estima mediante el número de celdas que satisfacen ψ > 0 multiplicado por el tamaño de celda apropiado; por tanto, también depende de la resolución.

Incluyo el CSV y las trayectorias de referencia de la malla de 81 puntos por eje. Son reproducibles con el propio script. La malla de 121 puntos ofrece un control básico de refinamiento, no una prueba de convergencia. Los datos no provienen de un experimento físico.

## Archivos

- `medio_biestable.py`: evolución por diferencias centradas y Euler explícito.
- `test_medio_biestable.py`: cuatro pruebas, incluida la evolución de referencia en ambas dimensiones.
- `requirements.txt`: dependencia fijada.
- `resultados_demo/`: resultados de referencia generados por este ejemplo.

## Alcance

Divulgo únicamente este problema autocontenido. El código de investigación original, los modelos ampliados y otros desarrollos se mantienen separados. Comprobé este ejemplo mediante pruebas locales. No dispone de revisión por pares ni de validación externa.

## Trabajo previo

- S. M. Allen y J. W. Cahn (1979), [A microscopic theory for antiphase boundary motion and its application to antiphase domain coarsening](https://doi.org/10.1016/0001-6160(79)90196-2).
- J. Carr y R. L. Pego (1989), [Metastable patterns in solutions of uₜ = ε²uₓₓ − f(u)](https://doi.org/10.1002/cpa.3160420502).

La contracción de interfaces curvas y la evolución muy lenta de interfaces 1D son fenómenos conocidos. Mi comparación de resolución finita no prueba estabilidad asintótica ni constituye por sí misma una nueva teoría gravitatoria.

[Criterios de investigación y uso de herramientas](https://johanska.github.io/metodo.html).

## Contacto

Johan Bedoya · [secu.quan@gmail.com](mailto:secu.quan@gmail.com)

## Licencia

[MIT](LICENSE) para los archivos de este repositorio (código, documentación asociada y resultados generados del ejemplo). Esta licencia no se extiende a manuscritos, modelos, software o datos originales no incluidos, ni modifica las licencias de mis otras publicaciones.

[Más publicaciones en Zenodo](https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Bedoya%2C%20Johan%22&l=list&p=1&s=10&sort=bestmatch).
