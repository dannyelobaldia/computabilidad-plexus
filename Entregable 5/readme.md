# Analizador léxico y sintáctico - Etapa V

## Descripción

Esta aplicación muestra los datos extraidos de documentos **.xml** similares al que se encuentra [en este repositorio](./mplus.xml).

Utilizando las funciones de [analizador léxico y sintáctico](../Entregable%204) se reconocen los elementos y luego se almacenan en una estructura de datos para posteriormente mostrarlos en la aplicación.

Este programa hace uso de la biblioteca **PLY** del lenguaje Python y ademas de **beautifulsoup4**, esta exclusivamente para realizar la busqueda estilo Google realizando una limpieza de los datos ya extraídos por **PLY**.

También se utiliza **QT** para manejar la interfaz gráfica.

## Instrucciones de uso

### Instalar lenguaje

Para correr el programa se necesita instalar Python:

``` bash
sudo apt install python3
```

### Instalar dependencias

Para la funcionalidad del programa *NO* se necesita instalar la dependecia de *PLY* ni *beautifulsoup4* puesto que ya viene dentro de la carpeta [Entregable 5](../Entregable%205/), pero se puede instalar directamente en **Python** de la siguiente forma:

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

Es posible que necesite instalar algunas dependencias de *QT* o de *matplotlib* y para eso puede realizar los siguientes comandos en la terminal:

``` bash
pip install PyQt5
pip install matplotlib
```

### Ejecutar el programa

Para ejecutar el programa, ingrese el siguiente comando en la línea de comandos dentro de la carpeta [Entregable 5](../Entregable%205/).

``` bash
python3 ./app.py
```

## Funciones del programa

Este programa cuenta con varias funcionalidades disponibles de forma intuitiva para el uso del usuario. A continuación se explican brevemente.

### Menú

El menú de inicio muestra en la parte superior la cantidad de Health Topics leídos del documento **.xml** y debajo muestra el día y hora en que se creó el documento.

Los botones que se muestran luego, en orden, son los siguientes:

* **Search Bar** \
    Es una barra de búsqueda dinámica estilo Google, en el sentido que muestra una preview de las similitudes encontradas entre los "Health Topics" del documento entero. El buscador se actualiza un segundo después de que el usuario termina de escribir automáticamente. Hacer "click" sobre cualquiera de los resultados abrirá una ventana de lectura del "Health Topic" correspondiente. El botón "back" devuelve a la pantalla de menú.

* **Show Topics** \
    Muestra por orden alfabético las entradas o "Health Topics" obtenidas. Al hacer "click" sobre cualquiera, se abrirá una ventana de lectura. El botón "back" devuelve a la pantalla de menú.

* **Information Cathegory Statistics** \
    Esta ventana muestra en el lado izquierdo la cantidad de entradas o "Health Topics" que tiene cada una de las categorías de información o "Info Category" obtenidas del documento **.xml**. Del lado derecho se muestra una lista con todas las "Info Category" obtenidas, que al hacer click en cualquiera despliega una lista con todos los "Health Topics" que forman parte de esa categoría. Al hacer click en cualquiera se abrirá una ventana de lectura.

* **Random Result (I'm feeling lucky)**\
    Esta funcionalidad está inspirada en la característica "I'm feeling luck" o "Me siento con suerte" de Google. Esta elige un Health Topic al azar entre todos los disponibles y abre su ventana de lectura. De esta forma el usuario puede encontrar entretenido investigar sobre un tema nuevo al azar.

* **Exit**\
    Termina la ejecución del programa.

### Ventana de lectura

En todos los casos en los que se abre una ventana de lectura sucede lo mismo. Esta ventana muestra el "Health Topic" al que se accedió con toda su información. Los enlaces, resaltados en azul y subrayados, abrirán el navegador del usuario para encontrar más información en la web al hacer "click" sobre ellos. En la parte superior de la ventana se encuentra una barra de búsqueda en la que el usuario puede ingresar alguna oración o palabra que quiera encontrar dentro del texto. Al hacer click en el botón "Search" o al presionar la tecla "Enter", si se encuentra la palabra se resaltará en el texto. Si hay varios resultados puede seguir presionando el botón de búsqueda e irán apareciendo los demás.

También contiene en la parte inferior dos botones. El primero, "export" permite exportar en un archivo de texto **.txt** el contenido del "Health Topic", mientras que el último botón "Back" permite devolverse a la ventana anterior.

## Créditos

Erick Sibaja Li: <erick.sibaja@ucr.ac.cr>\
Dannyel Obaldía Cordero: <dannyel.obaldia@ucr.ac.cr>
