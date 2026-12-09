from odoo import fields, models
# TODO Actividad7: para el campo calculado y la validación necesitarás importar
#   también "api" y, de odoo.exceptions, "ValidationError"
 
 
class Equipo(models.Model):
    _name = 'infotaller.equipo'
    _description = 'Equipo en reparación'
 
    name = fields.Char(string='Descripción', required=True)
    numero_serie = fields.Char(string='Número de serie')
 
    # TODO Actividad3: añade los campos del equipo
    #   - cliente_id: relación con el contacto que deja el equipo (res.partner)
    #   - fecha_entrada: fecha; por defecto, la de hoy
    #   - estado: desplegable con tres valores (recibido, reparando, listo);
    #             por defecto, recibido
    #   - averia: texto largo con la avería que describe el cliente
    #   - horas: horas de trabajo (número con decimales)
    #   - precio_hora: precio por hora (número con decimales); por defecto, 35
 
    # TODO Actividad6: haz que el campo cliente_id solo ofrezca los contactos
    #   marcados como clientes del taller
 
    # TODO Actividad7: añade el campo calculado "importe" (horas x precio por hora)
 
    # TODO Actividad7: añade una validación: las horas y el precio por hora
    #   no pueden ser negativos
    
