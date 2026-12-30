# Copyright 2026 Biricon IT Services GmbH
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    amazon_partner_link = fields.Char(related="company_id.amazon_partner_link", readonly=False, default="https://www.amazon.de/b?ascsubtag=992003560224671&ie=UTF8&node=27010405031&tag=milesandmore-21")
    amazon_partner_interval = fields.Integer(related="company_id.amazon_partner_interval", readonly=False, default=1440)
    amazon_partner_notice = fields.Boolean(related="company_id.amazon_partner_notice", readonly=False, default=False)
