{
    'name': 'InfoTaller',
    'version': '18.0.1.0.0',
    'summary': 'Equipos en reparación de InfoTaller XYZ',
    'description': 'Registro de los equipos que los clientes dejan en el taller para reparar.',
    'author': 'Nombre Apellido',  # TODO Actividad2: pon tu nombre
    'license': 'LGPL-3',
    'category': 'Services',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/equipo_views.xml',
        # TODO Actividad6: añade aquí el fichero de la vista heredada de contactos
    ],
    'application': True,
    'installable': True,
}
