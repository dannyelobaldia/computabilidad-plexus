# Notas de investigacion genetico


las funciones de mutar y crossover no son exitosas la gran mayoria de las veces, lo que provoca que casi siempre el programa solo escriba el primer resultado que encuentra y no logre encontrar mejores caminos

Forzar a solo devolver resultados correctos vuelve el programa extremadamente lento

el programa encuentra una solucion con mejor fitness apenas 1 o maximo 2 veces por ejecucion, incluso forzando busquedas enormes de miles de iteraciones, y de hecho no mejora con poblaciones mas pequenas


para la mutacion, se pasa con el nuevo metodo mas agresivo de 
255 nuevos caminos de 1240, 20% de success a
969 de 1256, es decir, 77% de success (despues de una iteracion, no en promedio estimable, pero la diferencia no puede ser coincidencia).

para crossover, la forma inicial (comprobando que cada par de nodos exista y tenga camino entre si) tiene
83 caminos nuevos de 1282, o sea solo un 6% de success
con el nuevo metodo (sigue comprobando pares de nodos) hay
135 de 1252, 10% de success que sigue  siendo muy poco
ahora quitando la comprobacion pero probando que fitness pase
129 de 1245, 10% de success. Aunque hay una pequena mejora, se prueba que no es suficientemente buena.

viendo los registros anteriores se hace una comprobacion de que si se pase el fit en las mutaciones, con los siguientes resultados
930 resultados buenos, 23 no pasan fit, 308 no son nuevos
de 1261, 930 resultados son buenos para un total de 73% de success que sigue siendo considerablemente bueno.

prueba dos para mezcla resulta en
1096 no fits, 135 buenos y 48 malos resultados, es decir, el mismo success de 10%

utilizando una funcion para reparar los caminos que quedan malos despues de un crossover, o por lo menos intentarlo, de forma que se aumente la tasa de exito en teoria, se obtiene
348 de 1221 exitos, aumentando a 28% la tasa de exito

Al notar que se estaban pudiendo repetir nodos y que ademas el nodo destino se estaba cambiando, se hicieron nuevos ajustes. Para estos ajustes se hizo una medida en conjunto de todos los resultados.
mutaciones:
1217 buenas, 5 malas, 53 igual al padre, 95% success
cruzado:
186 buenas, 1039 como el padre, 15% success (esto se debe dar con el repair, que no puede terminar por el nodo final, pero es esperado)

con otras pruebas el aproximado de cruzado es 16%


