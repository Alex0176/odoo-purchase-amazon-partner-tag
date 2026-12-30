# Copyright 2026 Biricon IT Services GmbH
# Proprietary - internal use only.
{
    "name": "Amazon Partner Tag for Company Purchases",
    "summary": "Once a day after login, staff open Amazon through the company's own partner link, "
               "so that no third-party partner link is attached to company purchases.",
    "version": "19.0.1.2.0",
    "category": "Supply Chain/Purchase",
    "author": "Biricon IT Services GmbH",
    "website": "https://www.biricon.eu/",
    "license": "OPL-1",
    "depends": ["purchase", "web"],
    "data": [
        "views/res_config_settings_views.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "purchase_amazon_partner_tag/static/src/amazon_tag_service.js",
        ],
    },
    "installable": True,
    "application": False,
}
