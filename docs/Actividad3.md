# Actividad3 · Completar el modelo de equipos

Responde debajo de cada pregunta. Sé breve: una o dos líneas bastan.

## Paso 6. Comprobarlo en Odoo

**Captura 1.** La lista de campos del modelo `infotaller.equipo` en Ajustes › Técnico.

![Captura 1](img/act3-1.png)

## Paso 7. Comprobarlo en pgAdmin

**Captura 2.** Las columnas de la tabla `infotaller_equipo` en pgAdmin.

![Captura 2](img/act3-2.png)

**Captura 3.** Los datos de la tabla (All Rows).

![Captura 3](img/act3-3.png)

1. ¿De qué tipo es la columna `cliente_id` en PostgreSQL? ¿Qué guarda exactamente y a qué tabla apunta su clave ajena?

2. Según la clave ajena, ¿qué le pasaría a un equipo si se borra su cliente? ¿Qué atributo del campo cambiarías si el taller no quisiera permitir borrar clientes con equipos?

3. En los equipos que ya existían, ¿qué valor tienen `estado`, `fecha_entrada`, `precio_hora` y `horas`? ¿Por qué unos tienen valor y otro no?

4. ¿La `fecha_entrada` de esos equipos antiguos es correcta para el taller? ¿Por qué?

5. ¿Qué se guarda en la columna `estado`: `recibido` o `Recibido`? ¿Qué pasaría con estos equipos si cambiaras el valor interno `recibido` por `entrada`?

6. ¿Qué columnas nuevas tienen **Not NULL?** marcado? ¿Qué atributo del código lo provoca?

7. ¿Por qué todavía no ves los campos nuevos en el formulario de un equipo?

## Ampliación (opcional)
