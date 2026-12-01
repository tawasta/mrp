from odoo import fields, models


class MrpBomLine(models.Model):
    _inherit = "mrp.bom.line"

    additional_product_tag_ids = fields.Many2many(
        related="product_id.additional_product_tag_ids",
    )
