from odoo import models, fields

class ProductPromoConfig(models.Model):
    _name = 'product.promo.config'
    _description = 'Configuración de Tipos de Promociones'
    _order = 'sequence, id'

    name = fields.Char(string="Nombre Interno", required=True, help="Ej: Efectivo")
    active = fields.Boolean(default=True)
    sequence = fields.Integer(default=10, string="Orden")
    
    # Configuración Visual
    label = fields.Char(string="Etiqueta Visible", required=True, 
                        help="Lo que se ve en el mensaje. Ej: Precio en efectivo")
    emoji = fields.Char(string="Emoji", default="💵")
    
    # Lógica
    default_discount = fields.Float(string="Descuento (%)", default=0.0)
    show_discount_label = fields.Boolean(string="Mostrar texto '(XX% OFF)'", default=True)

    def name_get(self):
        result = []
        for record in self:
            # Muestra un nombre descriptivo en los selectores
            name = f"{record.emoji} {record.name} (-{int(record.default_discount)}%)"
            result.append((record.id, name))
        return result