from odoo import fields, models


class ProductionProductsFromStockLocationLine(models.TransientModel):
    _name = "production_products.from.stock_location.line"
    _description = "Production product line from Stock Location"

    wizard_id = fields.Many2one(
        comodel_name="production_products.from.stock_location",
        string="Parent Wizard",
    )

    product_id = fields.Many2one(comodel_name="product.product", string="Product")

    location_id = fields.Many2one(comodel_name="stock.location", string="Location")

    qty = fields.Float(string="Quantity", digits=(6, 2))
