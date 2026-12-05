from odoo import api, fields, models


class ProductionProductsFromStockLocation(models.TransientModel):
    _name = "production_products.from.stock_location"
    _description = "Import Products from Stock location to MO"

    product_line_ids = fields.One2many(
        comodel_name="production_products.from.stock_location.line",
        inverse_name="wizard_id",
        string="Components",
    )

    production_ids = fields.Many2many("mrp.production")

    location_id = fields.Many2one(
        "stock.location",
        string="Stock Location",
    )

    all_location_ids = fields.Many2many(
        "stock.location",
        string="Searched Locations",
    )

    @api.onchange("location_id")
    def onchange_location(self):
        locations = self.get_stock_locations(self.location_id)
        self.product_line_ids = False

        line_model = self.env["production_products.from.stock_location.line"]

        for location in locations:
            quant_ids = self.env["stock.quant"].search(
                [("location_id", "=", location.id)]
            )

            for quant in quant_ids:
                if quant.available_quantity > 0:
                    self.product_line_ids += line_model.create(
                        {
                            "product_id": quant.product_id.id,
                            "qty": quant.available_quantity,
                            "location_id": quant.location_id.id,
                        }
                    )

    def get_stock_locations(self, location):
        location_ids = location.child_internal_location_ids
        self.all_location_ids = location_ids.ids
        return location_ids

    def import_products(self):
        for production in self.production_ids:
            stock_move = self.env["stock.move"]
            for line in self.product_line_ids:
                stock_move.create(
                    {
                        "product_id": line.product_id.id,
                        "product_uom_qty": line.qty,
                        "location_id": line.location_id.id,
                        "raw_material_production_id": production.id,
                    }
                )
