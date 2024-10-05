# Analizador léxico y sintáctico - Etapa V

## Descripción

Esta aplicación muestra los datos extraidos de documentos **.xml** similares al que se encuentra [en este repositorio](./mplus.xml).

Utilizando las funciones de [analizador léxico y sintáctico](../Entregable%204) se reconocen los elementos y estos elementos se almacenan en una estructura de datos para posteriormente mostrarlos en la aplicación.

Este programa hace uso de la biblioteca **PLY** del lenguaje Python y ademas de **beautifulsoup4** esta exclusivamente para realizar la busqueda tipo Google, ya que esta estaba leyendo los links y esto no deberia estar en nuestros resultados, por lo que se usa para la limpieza de datos ya extraidos por **PLY**.

Este programa tambien utiliza **QT** para manejar sus interfaces.

## Instrucciones de uso

### Instalar lenguaje

Para correr el programa se necesita instalar Python:

``` bash
sudo apt install python3
```

### Instalar dependencias

Para la funcionalidad del programa *NO* se necesita instalar la dependecia de *PLY* ni *beautifulsoup4* puesto que ya viene dentro de la carpeta de [Entregable 5](../Entregable%205/), pero se puede instalar directamente en **Python** de la siguiente forma:

``` bash
pip install ply
pip install beautifulsoup4
```

Si esto no funciona, también puede tratar con los siguientes comandos:

``` bash
pip3 install ply
pip3 install beautifulsoup4
```

``` bash
python -m pip install ply
python -m pip install beautifulsoup4
```

Es posible que necesite instalar algunas dependencias de *QT* o de *matplotlib* y para eso puede realizar los siguientes comandos en la terminalÑ

``` bash
pip install PyQt5
pip install matplotlib
```

### Ejecutar el programa

Para ejecutar el programa, ingrese el siguiente comando en la línea de comandos dentro de la carpeta [Entregable 5](../Entregable%205/).

``` bash
python3 ./app.py
```

## Creditos

Erick Sibaja Li: <erick.sibaja@ucr.ac.cr>\
Dannyel Obaldía Cordero: <dannyel.obaldia@ucr.ac.cr>
