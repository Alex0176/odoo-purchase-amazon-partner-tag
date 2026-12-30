# Copyright 2026 Biricon IT Services GmbH
import re

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

MARKETPLACES = [
    ("www.amazon.de", "amazon.de"),
    ("www.amazon.fr", "amazon.fr"),
    ("www.amazon.it", "amazon.it"),
    ("www.amazon.es", "amazon.es"),
    ("www.amazon.nl", "amazon.nl"),
    ("www.amazon.co.uk", "amazon.co.uk"),
    ("www.amazon.com", "amazon.com"),
]
TAG = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{1,62}$")


class ResCompany(models.Model):
    _inherit = "res.company"

    amazon_partner_tag = fields.Char(
        string="Amazon Partner Tag",
        help="The tag of the company's own Amazon partner account, for example mycompany-21. "
             "Empty switches the daily reminder off.")
    amazon_partner_marketplace = fields.Selection(
        MARKETPLACES, string="Amazon Marketplace", default="www.amazon.de", required=True)

    @api.constrains("amazon_partner_tag")
    def _check_amazon_partner_tag(self):
        for company in self:
            if company.amazon_partner_tag and not TAG.match(company.amazon_partner_tag):
                raise ValidationError(_(
                    "The Amazon partner tag may only contain letters, digits and hyphens, "
                    "for example mycompany-21."))

    def _amazon_partner_info(self):
        """What the web client needs for the daily reminder, or False."""
        self.ensure_one()
        tag = (self.amazon_partner_tag or "").strip()
        if not tag:
            return False
        return {"tag": tag, "url": "https://%s/?tag=%s" % (self.amazon_partner_marketplace, tag)}
