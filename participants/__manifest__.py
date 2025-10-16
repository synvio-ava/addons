# -*- coding: utf-8 -*-
{
    "name": "Participants",
    "summary": "",
    "description": """
    
    """,
    "author": "Synvio BV",
    "website": "https://www.synvio.be",
    "category": "Customizations",
    "version": "19.0.1.0",  # Use Odoo 19 versioning format
    "license": "Other proprietary",  # Custom license
    # Dependencies for the module to function properly
    "depends": ["base", "project"],
    # Data files always loaded
    "data": [
        "security/ir.model.access.csv",
        "views/project_task_views.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}
