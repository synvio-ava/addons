# -*- coding: utf-8 -*-
{
    'name': 'Comprehensive Odoo Example Module',
    'summary': 'Complete example module showcasing all field types, widgets, buttons, and Odoo features',
    'description': """
        A comprehensive educational example module for Odoo that demonstrates:
        
        ✓ All available field types:
          - Text fields (Char, Text, Html)
          - Numeric fields (Integer, Float, Monetary)
          - Boolean fields
          - Selection fields
          - Date and DateTime fields
          - Relational fields (Many2One, One2Many, Many2Many)
          - Special fields (Email, URL, Image, Binary)
        
        ✓ All widget types:
          - Text widgets (char, text, html, email, url)
          - Numeric widgets (integer, float, monetary, progressbar)
          - Boolean widgets (checkbox, toggle)
          - Selection widgets (selection, radio)
          - Date/Time widgets (date, datetime, time)
          - Relational widgets (many2one, many2many, one2many)
          - Specialized widgets (color picker, image, badge)
        
        ✓ View types:
          - List view with filters and grouping
          - Form view with tabs and sections
          - Search view with filters and groups
          - Kanban view with cards
          - Pivot/Analytics view
          - Graph/Chart view
          - Calendar view
        
        ✓ ORM Features:
          - Computed fields (stored and non-stored)
          - Onchange methods with validation
          - Create, Write, Delete overrides
          - Button actions with different types
          - Message/Activity tracking
        
        ✓ UI Elements:
          - Buttons with conditional visibility
          - Status workflow indicators
          - Notifications and alerts
          - Color indicators and badges
          - Help text and tooltips
        
        Perfect for learning and understanding Odoo's capabilities!
    """,

    'author': 'Synvio BV',
    'website': 'https://www.synvio.be',
    
    'category': 'Tools',
    'version': '19.0.1.0',
    'license': 'AGPL-3',

    # Module dependencies
    'depends': [
        'base',           # Core Odoo base module
        'mail',           # For messaging and activity features
    ],

    # Data files to load
    'data': [
        # Security access rules
        'security/ir.model.access.csv',
        
        # Views (forms, lists, searches)
        'views/views.xml',
        'views/line_and_tag_views.xml',
        
        # Menu items and actions
        'views/menu.xml',
    ],

    # Demo data (loaded only in demo mode)
    'demo': [
        'demo/demo.xml',
    ],

    # Module settings
    'installable': True,
    'application': True,
    'auto_install': False,
    'sequence': 1,
}
