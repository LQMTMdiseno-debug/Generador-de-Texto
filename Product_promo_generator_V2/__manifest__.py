{
    'name': 'Generador de Texto Promocional',
    'version': '2.0',
    'category': 'Sales',
    'summary': 'Generador de catálogos WhatsApp con configuraciones dinámicas',
    'description': """
        Permite generar listas de precios formateadas para WhatsApp.
        Incluye configuración de ilimitados tipos de precios (Efectivo, Lista, etc.)
        y selección dinámica al momento de generar.
    """,
    'depends': ['product', 'sale'],
    'data': [
        'security/ir.model.access.csv',
        'views/product_promo_config_view.xml',
        'views/product_promo_wizard_view.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}