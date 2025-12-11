from odoo import models, fields, api

class ProductPromoWizard(models.TransientModel):
    _name = 'product.promo.wizard'
    _description = 'Asistente de Texto Promocional'

    product_ids = fields.Many2many('product.template', string="Productos")
    
    # Selector de qué precios mostrar (Pre-selecciona todos los activos por defecto)
    promo_config_ids = fields.Many2many(
        'product.promo.config', 
        string="Precios a Incluir",
        default=lambda self: self.env['product.promo.config'].search([])
    )
    
    # Textos libres
    promo_header = fields.Text(string="Encabezado", placeholder="Ej: ¡Hola! Miren lo que ingresó...")
    promo_footer = fields.Text(string="Pie", default="*!No te olvides de revisar las promos que tenemos hoy para vos!*")
    
    # Salida
    text_output = fields.Text(string="Resultado", store=True)

    @api.model
    def default_get(self, fields_list):
        """ Carga inicial al abrir la ventana """
        res = super(ProductPromoWizard, self).default_get(fields_list)
        active_ids = self.env.context.get('active_ids', [])
        
        if active_ids:
            res['product_ids'] = [(6, 0, active_ids)]
            
            # Generamos el texto inicial
            products = self.env['product.template'].browse(active_ids)
            configs = self.env['product.promo.config'].search([])
            
            # Buscamos valores por defecto si existen en res, sino vacios
            header = res.get('promo_header', '')
            footer = res.get('promo_footer', "*!No te olvides de revisar las promos que tenemos hoy para vos!*")
            
            res['text_output'] = self._generate_text(products, configs, header, footer)
            
        return res

    @api.onchange('product_ids', 'promo_config_ids', 'promo_header', 'promo_footer')
    def _onchange_recalc(self):
        """ Recalcula cuando cambias cualquier cosa en el formulario """
        self.text_output = self._generate_text(
            self.product_ids, 
            self.promo_config_ids, 
            self.promo_header, 
            self.promo_footer
        )

    def _generate_text(self, products, configs, header, footer):
        if not products:
            return ""
        
        if not configs:
            return "⚠️ Por favor selecciona al menos un 'Tipo de Precio' arriba."

        texto = ""
        
        # 1. Encabezado
        if header:
            texto += f"{header}\n\n"

        # Ordenamos las configuraciones según su campo 'sequence'
        configs = configs.sorted(key=lambda r: r.sequence)

        # 2. Loop de Productos
        for product in products:
            # Saltamos productos sin precio base
            if not product.list_price:
                continue
                
            texto += f"🐾 *{product.name}*\n\n"

            # 3. Loop de Configuraciones (Tipos de precio)
            for config in configs:
                # Calculamos precio
                factor = 1 - (config.default_discount / 100.0)
                precio_final = round(product.list_price * factor)
                
                # Formato miles con punto
                precio_str = "{:,.0f}".format(precio_final).replace(",", ".")
                
                # Construcción de la etiqueta (Ej: 💵 Precio Efectivo (20% OFF):)
                label_line = f"{config.emoji} *{config.label}"
                if config.show_discount_label and config.default_discount > 0:
                    label_line += f" ({int(config.default_discount)}% OFF)"
                label_line += ":*"

                # Agregamos al bloque
                texto += f"{label_line}\n👉 ${precio_str}\n\n"
            
            texto += "-----------------------------------\n"

        # 4. Pie
        if footer:
            texto += footer

        return texto