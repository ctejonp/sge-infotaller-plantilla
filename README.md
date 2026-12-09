# InfoTaller

Módulo de Odoo 18 para registrar los equipos que los clientes dejan en el taller **InfoTaller XYZ**.

- **Autor/a:** Nombre Apellido
- **Versión de Odoo:** 18.0 (Community)
- **Módulo:** Sistemas de Gestión Empresarial · 2º DAM

## 1. Qué hace el módulo

<!-- Explica en 3-5 líneas qué hace el módulo y para quién. -->

## 2. Instalación

1. Clonar el repositorio en la carpeta de desarrollo del servidor, con el nombre `infotaller`:
   `git clone <URL de tu repositorio> /srv/odoo-dev/infotaller`
2. Reiniciar Odoo: `sudo systemctl restart odoo18`
3. En Odoo, con el modo desarrollador activo: **Aplicaciones › Actualizar lista de aplicaciones**.
4. Buscar **InfoTaller** (quitando el filtro *Aplicaciones* del buscador) e instalar.

## 3. Estructura

| Fichero | Contenido |
|---|---|
| `__manifest__.py` | |
| `models/equipo.py` | |
| `security/ir.model.access.csv` | |
| `views/equipo_views.xml` | |
| `docs/` | Respuestas y capturas de las actividades |

## 4. Componentes

<!-- Un apartado por componente: modelo, vistas, búsqueda, herencia, campo calculado.
     Para cada uno: qué es, en qué fichero está y una captura. -->

## 5. Pruebas

| Nº | Qué se prueba | Pasos | Resultado esperado | Resultado obtenido | ¿OK? |
|---|---|---|---|---|---|
| 1 | | | | | |

## 6. Incidencias

| Fecha | Incidencia (mensaje de error) | Causa | Solución |
|---|---|---|---|
| | | | |

## 7. Progreso

- [ ] Actividad1: entorno preparado
- [ ] Actividad2: módulo de partida instalado y leído
- [ ] Actividad3: campos del modelo
- [ ] Actividad4: vistas y permisos
- [ ] Actividad5: vista de búsqueda
- [ ] Actividad6: herencia de contactos
- [ ] Actividad7: campo calculado, validación, pruebas y README
