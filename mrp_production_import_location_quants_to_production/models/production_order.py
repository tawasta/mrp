from odoo import models


class ProductionOrder(models.Model):
    _inherit = "mrp.production"

    def open_stock_location_to_production_wizard(self):
        wizard_id = self.env["production_products.from.stock_location"].create(
            {"production_ids": self.ids}
        )

        return {
            "type": "ir.actions.act_window",
            "res_model": "production_products.from.stock_location",
            "view_type": "form",
            "view_mode": "form",
            "res_id": wizard_id.id,
            "target": "new",
        }
