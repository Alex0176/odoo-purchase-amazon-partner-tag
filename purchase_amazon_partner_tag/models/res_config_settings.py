# Copyright 2026 Biricon IT Services GmbH
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    # no defaults here: a default on a related settings field is written to the company
    # as soon as any other setting is saved
    amazon_partner_link = fields.Char(related="company_id.amazon_partner_link", readonly=False)
    amazon_partner_interval = fields.Integer(related="company_id.amazon_partner_interval", readonly=False)
    amazon_partner_notice = fields.Boolean(related="company_id.amazon_partner_notice", readonly=False)
