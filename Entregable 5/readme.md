Para correrlo actualmente

/usr/bin/python3 "/home/erick-sibaja/Desktop/tareas-programadas-plexus/Entregable 5/app.py"

# Analizador léxico y sintáctico - Etapa IV

## Descripción

Este programa implementa el guardado de los elementos capturados por la gramática definida en la entrega anterior en una estructura de diccionario dinámica en Python.

Utilizando las funciones de [analizador léxico y sintáctico](../Entregable%203.5%20fixes) se reconocen elementos en un texto **.xml** con un formato similar al documento que se encuentra [en este repositorio](./mplus_topics_2024-08-10.xml) y estos elementos se almacenan en una estructura de datos para posteriormente darle uso en la aplicación de usuario. 

Este programa hace uso de la biblioteca **PLY** del lenguaje Python.


## Instrucciones de uso

### Instalar lenguaje

Para correr el programa se necesita instalar Python:

``` bash
sudo apt install python3
```

### Instalar dependencias

Para la funcionalidad del programa *NO* se necesita instalar la dependecia de *PLY* puesto que ya viene dentro de la carpeta de [Entregable 4](../Entregable%204/), pero se puede instalar directamente en **Python** de la siguiente forma:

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

Para ejecutar el programa, ingrese el siguiente comando en la línea de comandos dentro de la carpeta [Entregable  4](../Entregable%204/).

``` bash
python3 ./storer.py
```

## Creditos

Erick Sibaja Li: <erick.sibaja@ucr.ac.cr>\
Dannyel Obaldía Cordero: <dannyel.obaldia@ucr.ac.cr>
