from odoo import models


class ProductionProductsFromStockLocation(models.TransientModel):
    _inherit = "production_products.from.stock_location"

    def import_products(self):
        res = super().import_products()
        for production in self.production_ids:
            account_id = self.location_id.analytic_account_id
            if account_id:
                distr = dict()
                distr[account_id.id] = 100

                production.analytic_distribution = distr
        return res
