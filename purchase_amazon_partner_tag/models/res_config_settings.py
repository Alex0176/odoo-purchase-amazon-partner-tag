# Copyright 2026 Biricon IT Services GmbH
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    amazon_partner_link = fields.Char(related="company_id.amazon_partner_link", readonly=False)
    amazon_partner_interval = fields.Integer(related="company_id.amazon_partner_interval", readonly=False)
    amazon_partner_notice = fields.Boolean(related="company_id.amazon_partner_notice", readonly=False)
