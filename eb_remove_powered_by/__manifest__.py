{
    'name': "Remove Powered by Odoo from Website, Email Template, Portal & POS",
    'version': '19.0.1.0.0',
    'summary': """Remove or replace 'Powered by Odoo' remove powered by odoo remove odoo branding hide powered by odoo replace powered by odoo replace pos order receipt
    custom branding odoo odoo branding remover odoo white label odoo white labeling odoo remove footer odoo login page branding remove pos order receipt
    odoo website branding odoo pos branding odoo portal branding odoo rebranding remove odoo customize footer odoo remove logo powered by odoo customization""",
    'category': 'Branding',
'description': """
    Remove/Replace Powered by Odoo from Website, POint Of Sale & Portal
    ================================
    <keywords>
    remove powered by odoo
    remove odoo branding
    hide powered by odoo
    replace powered by odoo
    custom branding odoo
    odoo branding remover
    odoo white label
    odoo white labeling
    odoo remove footer
    odoo login page branding
    odoo website branding
    odoo pos branding
    odoo point of sale order receipt
    odoo portal branding
    odoo rebranding
    remove odoo copyright
    odoo customize footer
    odoo remove logo
    powered by odoo customization
    """,
    'author': 'echoBitz IT Solutions Pvt. Ltd.',
    'price': '14.00',
    'currency': 'USD',
    "category": "Authentication",
    'license': 'OPL-1',
    'sequence': -110,
    'live_test_url': 'https://www.echobitzit.com/contactus',
    'depends': ['base', 'contacts', 'point_of_sale'],
    'data': [
        'views/res_config_settings_views.xml',
        'views/website_footer_views.xml',
        'views/website_footer_views.xml',
        'views/mail_template_views.xml',
        'views/login_layout_views.xml',
        'views/portal_record_sidebar_views.xml',
    ],
    'installable': True,
    'application': True,
    'assets': {
        "point_of_sale._assets_pos": [
            "eb_remove_powered_by/static/src/js/pos_poweredby.js",
            "eb_remove_powered_by/static/src/xml/pos_receipt_views.xml",
        ],
        'point_of_sale.customer_display_assets': [
            'eb_remove_powered_by/static/src/js/customer_display_pos.js',
            'eb_remove_powered_by/static/src/xml/customer_display_pos.xml',
        ],
    },
    'images': ['static/description/banner.gif'],
}
