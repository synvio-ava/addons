# -*- coding: utf-8 -*-
{
    "name": "Synvio Branding - Remove Powered by Odoo",
    "summary": "Replace 'Powered by Odoo' with Synvio branding across website, email, portal and POS",
    "description": """
        Remove/Replace 'Powered by Odoo' from:
        - Point of Sale receipts and customer display
        - Email templates
        - Website footer
        - Login page
        - Portal sidebar
        
        Replaces with Synvio branding: 'Aangeboden door' with Synvio logo
    """,
    "author": "Synvio BV",
    "website": "https://www.synvio.be",
    "category": "Customizations",
    "version": "19.0.1.0",
    "license": "Other proprietary",
    "depends": ["base"],
    "data": [
        "views/favicon_views.xml",
        "views/website_footer_views.xml",
        "views/mail_template_views.xml",
        "views/login_layout_views.xml",
        "views/portal_record_sidebar_views.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "synvio_styling/static/src/css/odoo_logo_override.css",
            "synvio_styling/static/src/js/odoo_logo_patch.js",
        ],
        "point_of_sale._assets_pos": [
            "synvio_styling/static/src/xml/pos_receipt_views.xml",
        ],
        "point_of_sale.customer_display_assets": [
            "synvio_styling/static/src/xml/customer_display_pos.xml",
        ],
    },
    "installable": True,
    "application": True,
    "auto_install": True,
}
