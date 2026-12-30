# Copyright 2026 Biricon IT Services GmbH
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
import re
from urllib.parse import urlsplit

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

TAG = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{1,62}$")
HOST = re.compile(r"^www\.amazon\.(de|at|fr|it|es|nl|pl|se|com\.be|co\.uk|com)$")


def amazon_address(value):
    """The address to open for what the administrator entered: a bare partner tag or a whole
    Amazon link with every parameter the partner programme needs. None if it is neither."""
    value = (value or "").strip()
    if not value:
        return False
    if TAG.match(value):
        return "https://www.amazon.de/?tag=%s" % value
    if any(c.isspace() or ord(c) < 32 for c in value):
        return None
    try:
        parts = urlsplit(value)
        port = parts.port
    except ValueError:
        return None
    if parts.scheme != "https" or port or parts.username or parts.password:
        return None
    if not HOST.match((parts.hostname or "").lower()):
        return None
    return value


class ResCompany(models.Model):
    _inherit = "res.company"

    amazon_partner_link = fields.Char(
        string="Amazon Partner Link",
        help="Either the company's own partner tag, for example mycompany-21, or the whole Amazon "
             "link of a partner or bonus programme with all its parameters. "
             "Empty switches the module off.")

    amazon_partner_interval = fields.Integer(
        string="Load in the Background Every (Minutes)", default=0,
        help="The web client requests the link unseen at this interval while a user works in the "
             "backend. 0 switches it off. Whether Amazon counts such a request depends on the "
             "browser: many browsers send no Amazon cookies with a request from another site.")
    amazon_partner_notice = fields.Boolean(
        string="Daily Notice with Button", default=True,
        help="Once a day and per browser, show a notice with a button that opens Amazon through "
             "the link in a new tab. This works in every browser.")

    _amazon_partner_interval_check = models.Constraint(
        "CHECK(amazon_partner_interval >= 0 AND amazon_partner_interval <= 1440)",
        "The interval must be between 0 and 1440 minutes.")

    @api.constrains("amazon_partner_link")
    def _check_amazon_partner_link(self):
        for company in self:
            if amazon_address(company.amazon_partner_link) is None:
                raise ValidationError(_(
                    "Enter a partner tag such as mycompany-21 or a link that starts with "
                    "https://www.amazon. followed by the marketplace."))

    def _amazon_partner_info(self):
        """What the web client needs, or False."""
        self.ensure_one()
        url = amazon_address(self.amazon_partner_link)
        if not url:
            return False
        return {"url": url, "interval": max(self.amazon_partner_interval or 0, 0),
                "notice": bool(self.amazon_partner_notice)}
