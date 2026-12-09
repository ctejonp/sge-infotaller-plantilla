# Actividad2 · Instalar y leer el módulo de partida

Responde debajo de cada pregunta. Sé breve: una o dos líneas bastan.

## Paso 1. Instalar el módulo

1. ¿De qué módulo depende InfoTaller? ¿Por qué crees que no necesita ninguno más, como Ventas o Inventario?

2. ¿En qué orden carga Odoo los ficheros de `data`? ¿Por qué crees que el de seguridad va primero?

3. Busca InfoTaller en Aplicaciones con el filtro *Aplicaciones* puesto y quitado. ¿Qué relación tiene con `'application': True`?

4. ¿Qué crees que pasaría si borraras la línea `from . import equipo` de `models/__init__.py`? Razónalo; no lo pruebes.

## Paso 2. El modelo de equipos

**Captura 1.** La lista de equipos con los dos registros.

![Captura 1](img/act2-1.png)

5. ¿Cuál es el nombre técnico del modelo? ¿Cómo se llamará su tabla?

6. ¿Qué ha ocurrido al guardar sin descripción? ¿Y con el equipo sin número de serie? ¿Qué parte del código explica la diferencia?

## Paso 3. La tabla en PostgreSQL

**Captura 2.** Las columnas de `infotaller_equipo` en pgAdmin (pestaña **Columns** de **Properties**).

![Captura 2](img/act2-2.png)

7. ¿Quién crea las columnas `id`, `create_uid`, `create_date`, `write_uid` y `write_date`, y para qué sirve cada una?

## Paso 4. Los permisos

8. ¿Qué usuarios pueden borrar equipos? ¿Qué cambiarías para que pudieran consultar y modificar equipos, pero no borrarlos?

## Paso 5. Vistas, acción y menú

9. ¿Qué campos muestra la vista de lista y cuáles el formulario? ¿Qué etiqueta del XML hace que en el formulario aparezcan las etiquetas «Descripción» y «Número de serie» a la izquierda de cada valor?

10. Completa la cadena e indica en cada flecha qué atributo o campo del XML las une:
    menú raíz `InfoTaller` → menú `Equipos` → … → … → vistas.

## Paso 6. Lo que falta: los TODO

11. Completa la tabla:

| Fichero | Qué pide el TODO | Actividad |
|---|---|---|
| | | |

## Paso 7. El ciclo de trabajo

12. En el cambio del XML (nombre del menú), ¿qué has tenido que hacer para verlo?

13. En el cambio de Python (etiqueta del campo), ¿qué has tenido que hacer? ¿Por qué es distinto del caso anterior?

## Paso 8. Un error provocado

**Captura 3.** La ventana de error de Odoo.

![Captura 3](img/act2-3.png)

**Captura 4.** La línea del log que indica la causa.

![Captura 4](img/act2-4.png)

14. ¿Qué fichero, qué zona y qué causa indica el log? ¿Cómo lo has resuelto?

## Ampliación (opcional)
