# Análisis de algoritmos para problema del Camino más Largo

## Descripción

Este proyecto realiza la comparación de tres diferentes algoritmos para la resolución de un problema del camino más largo. Si una persona va a un país, a una ciudad específica, y tiene cierta cantidad de días para llegar a otra ciudad, desearía como turista visitar la mayor cantidad de ciudades aledañas en ese límite de tiempo. 

Bajo esta premisa, se plantea un problema del camino más largo en un grafo que busca encontrar un camino entre dos nodos diferentes en el que se visite la mayor cantidad de nodos diferentes sin exceder la suma de los pesos de las aristas de los nodos visitados.

Los tres algoritmos usados son: Fuerza Bruta, *Worst Fit* (Heurística) y Algoritmo Genético (Metaheurística).

Los tres algoritmos se encuentran implementados en el lenguaje de programación **Python** utilizando las bibliotecas *random, time, collections* para generar los grafos y procesarlos, y las bibliotecas *matplotlib, networkx* para la visualización gráfica de los resultados.

## Instrucciones de uso

### Instalar lenguaje

Para correr el programa se necesita instalar Python:

``` bash
sudo apt install python3
```

### Instalar dependencias

Este proyecto además requiere que usted instale las bibliotecas *matplotlib* y *networkx* de la siguiente forma:

``` bash
pip install matplotlib
pip install networkx
```

Si esto no funciona, también puede tratar con los siguientes comandos:

``` bash
pip3 install matplotlib
pip3 install networkx
```

``` bash
python -m pip install matplotlib
python -m pip install networkx
```

Si se encuentra trabajando en una máquina virtual de Ubuntu, puede utilizar los siguientes comandos:

``` bash
sudo apt-get install python3-matplotlib
sudo apt-get install python3-networkx
```

### Ejecutar los programas

Para ejecutar los programas, ingrese el nombre del programa que desee ejecutar de la siguiente forma, en una línea de comandos dentro de la carpeta [Entregable 2](../Entregable%202/).

``` bash
python3 ./CaminoMasLargoBruto.py
python3 ./CaminoMasLargoGenetico.py
python3 ./CaminoMasLargoHeuristic.py
```

Los programas le solicitarán cuál de los tres grafos predeterminados desea ejecutar. Ingrese en la línea de comandos en ejecución el comando del grafo que desee ejecutar, *"small" "medium" "large"*.

``` bash
Select graph size (small/medium/large):
```

A excepción del programa con el algoritmo de fuerza bruta, los demás le solicitarán también si desea visualizar gráficamente el camino más óptimo obtenido. Ingrese una *"Y" o "y"* si desea que se muestre, o cualquier otro cáracter en caso contrario.

``` bash
Do you want to see the graph? [Y/n]:
```

## Funciones de los programas

Al ejecutar los programas de la forma que se mostró anteriormente, puede esperar en su consola o línea de comandos una impresión con los resultados de la ejecución. Por ejemplo:

#### Algoritmo genético:
``` bash
Longest path length: 16
Longest path duration: 87
Longest path: ['A', 'I', 'E', 'P', 'H', 'Q', 'F', 'S', 'R', 'G', 'L', 'C', 'T', 'N', 'M', 'K']
Execution time: 0.406352 seconds
Percentage of nodes visited: 84.21%
```

*Length* se refiere a la cantidad de nodos visitados, mientras que *duration* corresponde a la suma total de todas las aristas. *Path* es la sucesión de nodos encontrada, *time* la cantidad de segundos que tarda el programa en ejecutar el recorrido y *percentage of nodes visited* se ve como el porcentaje del total de nodos en el grafo que fueron recorridos.

En una pestaña flotante, si seleccionó la opción de visualizar el grafo, aparecerá el grafo, y destacado en un color diferente el camino específico que fue recorrido.

## Datos técnicos

El algoritmo genético posee ciertas variables que no están para disposición del usuario modificarlas, basadas en una serie de pruebas con el grafo "large" para encontrar un resultado óptimo, balanceando mejores resultados con una duración de ejecución más corta. Si desea entrar al código y modificarlos por usted mismo, lo puede hacer. Si desea revisar las pruebas, estas se encuentran en el documento [pruebas.txt](./pruebas.txt).

max_retries: Hacerlo más grande puede generar mejores padres iniciales.
``` Python
def random_path(self, start, end, max_retries=10):
```
tries, population_size: Tries es la cantidad de búsquedas sin un nuevo mejor resultado que permite el algoritmo, population_size es la cantidad de caminos que se crean y actualizan en cada iteración.
``` Python
def run_graph(self, start, end, time_limit, tries=100, population_size=750):
```
probabilidad de generar crossovers (1-# probabilidad de generar mutaciones).
``` Python
if random.random() < 0.75:
```

El algoritmo bruto es directo, por lo que no tiene parámetros de este tipo. La heurística sí tiene un parámetro de greedyness, que es qué tan agresivo se comporta para capturar un camino.

max_solutions:
``` Python
def run_graph(self, start, end, time_limit, max_solutions = 5):
```


## Créditos

Erick Sibaja Li: <erick.sibaja@ucr.ac.cr>\
Dannyel Obaldía Cordero: <dannyel.obaldia@ucr.ac.cr>
