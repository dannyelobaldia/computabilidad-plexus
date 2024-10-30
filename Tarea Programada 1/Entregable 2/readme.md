# Analizador léxico y sintáctico - Etapa II

## Descripción

Este programa es una implementación de un "[lexer](./lexer.py)" en el lenguaje de programación Python. Es un programa encargado de clasificar "etiquetas" o "tokens" para, en una próxima etapa, lograr realizar un análisis sintáctico en base a estos. Esto es específicamente para archivos de texto con la extensión **".xml"**.

El lexer contiene las clasificaciones que pueden ser encontradas dentro de un archivo [similar al que contiene este repositorio](./mplus_topics_2024-08-10.xml) y se encarga de reconocerlos o clasificarlos según se van reconociendo en el archivo de entrada. Esta identificación es reportada en la línea de comandos del sistema operativo.

## Instrucciones de uso

### Instalar lenguaje

Para correr el programa se necesita instalar Python:

``` bash
sudo apt install python3
```

### Instalar dependencias

Para la funcionalidad del programa *NO* se necesita instalar la dependecia de *PLY* puesto que ya viene dentro de la carpeta de [Entregable 2](../Entregable%202/), pero se puede instalar directamente en **Python** de la siguiente forma:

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

Para ejecutar el programa, ingrese el siguiente comando en la línea de comandos dentro de la carpeta [entregable 2](../Entregable%202/).

``` bash
python3 ./lexer.py
```

## Creditos

Erick Sibaja Li: <erick.sibaja@ucr.ac.cr>\
Dannyel Obaldía Cordero: <dannyel.obaldia@ucr.ac.cr>
