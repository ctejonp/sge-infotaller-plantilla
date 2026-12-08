# Actividad2 · Instalar y leer el módulo de partida

Responde debajo de cada pregunta. Sé breve: una o dos líneas bastan.

## A. Instalación

**Captura 1.** La aplicación InfoTaller con los dos equipos que has creado.

![Captura 1](img/act2-1.png)

**Captura 2.** Salida de `\d infotaller_equipo` en PostgreSQL.

![Captura 2](img/act2-2.png)

## B. Lectura del módulo

### `__manifest__.py`

1. ¿De qué módulo depende InfoTaller? ¿Qué pasaría si ese módulo no estuviera instalado?
2. ¿Qué ficheros carga al instalarse y en qué orden? ¿Por qué crees que el de seguridad va primero?
3. ¿Qué cambia en Odoo por tener `'application': True`?

### `__init__.py` y `models/__init__.py`

4. Explica con tus palabras cómo llega Odoo hasta la clase `Equipo` partiendo de la carpeta del módulo.

### `models/equipo.py`

5. ¿Cuál es el nombre técnico del modelo? ¿Y el nombre de su tabla en PostgreSQL?
6. Enumera sus campos con su tipo. ¿Qué hace `required=True`? Compruébalo intentando guardar un equipo sin descripción y explica qué ocurre.
7. La tabla tiene columnas que no aparecen en el fichero (`id`, `create_uid`, `create_date`…). ¿Quién las crea y para qué sirven?

### `security/ir.model.access.csv`

8. Explica qué significa cada columna de la línea de permisos. ¿Qué usuarios pueden borrar equipos?

### `views/equipo_views.xml`

9. ¿Qué vistas define el fichero? ¿De qué tipo es cada una y a qué modelo pertenecen?
10. Completa la cadena que sigue Odoo cuando pulsas el menú **Equipos**:
    menú raíz `InfoTaller` → menú `Equipos` → … → … → vistas.

### Lo que falta

11. Busca todos los `TODO` del módulo (Ctrl + Mayús + F) y anota en qué fichero está cada uno y en qué actividad se hará.

| Fichero | TODO | Actividad |
|---|---|---|
| | | |

## C. Ciclo de trabajo

12. Cambio en el XML (nombre del menú). ¿Qué has tenido que hacer para verlo?
13. Cambio en el `.py` (etiqueta del campo). ¿Qué has tenido que hacer para verlo? ¿Por qué es distinto del caso anterior?

**Captura 3.** Ventana de error de Odoo al actualizar con el campo `cliente_id` en la vista.

![Captura 3](img/act2-3.png)

**Captura 4.** La línea del log que indica la causa del error.

![Captura 4](img/act2-4.png)

14. ¿Qué fichero, qué línea y qué causa indica el log? ¿Cómo lo has resuelto?
