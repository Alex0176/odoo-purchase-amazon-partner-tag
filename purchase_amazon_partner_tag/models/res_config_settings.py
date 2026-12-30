# Copyright 2026 Biricon IT Services GmbH
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    amazon_partner_tag = fields.Char(related="company_id.amazon_partner_tag", readonly=False)
    amazon_partner_marketplace = fields.Selection(
        related="company_id.amazon_partner_marketplace", readonly=False, required=True)
