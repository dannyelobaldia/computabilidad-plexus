# Analizador léxico y sintáctico - Etapa III.5

## Descripción

Este programa utiliza la implementación realizada en la etapa anterior de un analizador léxico "lexer" en Python y agrega a esta la función de analizador sintáctico "[parser](./parser.py)". Mediante la definición de estructuras gramaticales utilizando los "tokens" definidos en la etapa del "lexer" se logra analizar un texto de entrada con formato similar al documento que se encuentra [en este repositorio](./mplus_topics_2024-08-10.xml). Este programa utiliza la biblioteca **PLY** del lenguaje Python.

## Instrucciones de uso

### Instalar lenguaje

Para correr el programa se necesita instalar Python:

``` bash
sudo apt install python3
```

### Instalar dependencias

Para la funcionalidad del programa *NO* se necesita instalar la dependecia de *PLY* puesto que ya viene dentro de la carpeta de [Entregable 3.5](../Entregable 3.5 fixes/), pero se puede instalar directamente en **Python** de la siguiente forma:

``` bash
pip install ply
```

Si esto no funciona, también puede tratar con los siguientes comandos:

``` bash
pip3 install ply
```

``` bash
python -m pip install ply
```

### Ejecutar el programa

Para ejecutar el programa, ingrese el siguiente comando en la línea de comandos dentro de la carpeta [entregable 3.5](../Entregable 3.5 fixes/).

``` bash
python3 ./parser.py
```

## Creditos

Erick Sibaja Li: <erick.sibaja@ucr.ac.cr>\
Dannyel Obaldía Cordero: <dannyel.obaldia@ucr.ac.cr>
