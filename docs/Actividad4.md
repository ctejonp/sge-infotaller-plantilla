# Actividad4 · Vistas, acción y permisos

Responde debajo de cada pregunta. Sé breve: una o dos líneas bastan.

## Paso 4. Actualizar y probar las vistas

**Captura 1.** La lista de equipos con las seis columnas.

![Captura 1](img/act4-1.png)

**Captura 2.** El formulario de un equipo completo.

![Captura 2](img/act4-2.png)

1. ¿Has tenido que reiniciar el servicio en esta actividad? ¿Por qué?

2. ¿Qué cambia si quitas `options="{'clickable': '1'}"` de la barra de estado?

3. ¿Qué pasaría si escribieras los campos directamente dentro del `<group>` exterior, sin los dos grupos interiores?

4. ¿Qué ves si quitas `nolabel="1"` del campo `averia`? ¿Y si quitas `colspan="2"`?

## Paso 6. Probar los permisos con otro usuario

**Captura 3.** El mensaje de Odoo cuando Daniel intenta borrar un equipo.

![Captura 3](img/act4-3.png)

5. Copia las dos líneas de tu `ir.model.access.csv` y explica qué permite cada una.

6. ¿Qué mensaje muestra Odoo cuando Daniel intenta borrar? ¿Qué te dice sobre el modelo y la operación?

7. ¿Qué crees que pasaría si borraras la segunda línea del CSV y actualizaras? ¿Quién podría borrar equipos entonces?

8. ¿Por qué este reparto de permisos sigue el principio de mínimo privilegio?

## Ampliación (opcional)
