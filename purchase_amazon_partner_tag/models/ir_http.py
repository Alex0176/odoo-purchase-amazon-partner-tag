# Copyright 2026 Biricon IT Services GmbH
from odoo import models


class IrHttp(models.AbstractModel):
    _inherit = "ir.http"

    def session_info(self):
        info = super().session_info()
        if info.get("is_internal_user"):
            info["amazon_partner"] = self.env.company.sudo()._amazon_partner_info()
        return info
