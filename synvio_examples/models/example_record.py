# -*- coding: utf-8 -*-
"""
Main Example Record Model
Demonstrates all field types and widgets available in Odoo
"""

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
from datetime import datetime, timedelta
from markupsafe import Markup, escape


class ExampleRecord(models.Model):
    """
    Comprehensive example model showcasing all Odoo field types and widgets.
    
    This model demonstrates:
    - All field types (Text, Numeric, Boolean, Date, Relational, Binary)
    - All widget variations
    - Computed fields and constraints
    - ORM method overrides
    - Button actions and workflows
    """
    _name = 'example.record'
    _description = 'Example Record - Complete Feature Showcase'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'sequence, create_date desc'

    # ========================================
    # BASIC FIELDS
    # ========================================
    
    sequence = fields.Integer(
        string='Sequence',
        default=10,
        help='Used for manual ordering via drag and drop'
    )
    
    name = fields.Char(
        string='Record Name',
        required=True,
        default='New Record',
        tracking=True,
        help='Main identifier for this example record'
    )
    
    active = fields.Boolean(
        string='Active',
        default=True,
        help='Archive records instead of deleting them'
    )
    
    # ========================================
    # TEXT FIELDS - Various text input widgets
    # ========================================
    
    example_name = fields.Char(
        string='Example Name',
        required=True,
        help='The main identifier for this example record'
    )
    
    example_description = fields.Text(
        string='Detailed Description',
        help='Long form text content for detailed information'
    )
    
    example_html_content = fields.Html(
        string='Rich Text Content',
        help='HTML content with formatting options'
    )
    
    example_char_emojis = fields.Char(
        string='Text with Emojis (char_emojis)',
        help='Single line text field with emoji picker support'
    )
    
    example_text_emojis = fields.Text(
        string='Multiline Text with Emojis (text_emojis)',
        help='Multiline text field with emoji picker support'
    )
    
    example_text_sms = fields.Text(
        string='SMS Text (sms_widget)',
        help='Multiline text optimized for SMS messaging with character counter'
    )
    
    example_ace_editor = fields.Text(
        string='Code Editor (ace)',
        help='Advanced code editor with syntax highlighting'
    )
    
    example_email = fields.Char(
        string='Email (email)',
        help='Email field with validation'
    )
    
    example_url = fields.Char(
        string='URL (url)',
        help='URL field with validation and link'
    )
    
    example_phone = fields.Char(
        string='Phone (phone)',
        help='Phone number with click-to-call'
    )
    
    example_domain = fields.Char(
        string='Domain (domain)',
        default='[]',
        help='Visual domain filter builder'
    )
    
    example_color = fields.Char(
        string='Color Text (color)',
        help='Text field that can be used with color widget'
    )
    
    example_badge = fields.Char(
        string='Badge (badge)',
        help='Text displayed as colored badge/tag'
    )
    
    example_reference = fields.Reference(
        string='Reference (reference)',
        selection=[
            ('res.partner', 'Contact'),
            ('res.users', 'User'),
            ('res.company', 'Company'),
        ],
        help='Reference to different model types'
    )
    
    example_copy_clipboard = fields.Char(
        string='Copy to Clipboard',
        help='Text with copy-to-clipboard button'
    )
    
    example_copy_url_clipboard = fields.Char(
        string='Copy URL to Clipboard',
        help='URL with copy-to-clipboard button'
    )
    
    example_image_url = fields.Char(
        string='Image URL',
        help='URL to image with preview'
    )
    
    example_tour_start = fields.Char(
        string='Tour Starter',
        help='Widget to start a tour'
    )
    
    example_google_slide = fields.Char(
        string='Google Slide Viewer',
        help='Embed Google Slides presentation'
    )
    
    example_field_selector = fields.Char(
        string='Field Selector',
        help='Select fields from a model'
    )
    
    example_iframe = fields.Char(
        string='iFrame URL',
        help='Embed external URL in iframe'
    )
    
    example_label = fields.Selection(
        [('info', 'Information'), ('success', 'Success'), ('warning', 'Warning'), ('danger', 'Danger')],
        string='Label',
        help='Display text as label/badge'
    )
    
    # ========================================
    # NUMERIC FIELDS - Numbers, currency, progress
    # ========================================
    
    example_integer = fields.Integer(
        string='Integer Number',
        default=0,
        help='Whole number field'
    )
    
    example_float = fields.Float(
        string='Decimal Number',
        digits=(12, 2),
        default=0.0,
        help='Decimal number with precision'
    )
    
    example_percentage = fields.Float(
        string='Percentage (%)',
        default=0.0,
        help='Percentage field (0-100)'
    )
    
    example_percentpie = fields.Float(
        string='Percentage Pie',
        default=0.0,
        help='Percentage shown as pie chart'
    )
    
    example_progressbar = fields.Float(
        string='Progress Bar',
        default=0.0,
        help='Progress bar visualization (0-100)'
    )
    
    example_monetary = fields.Monetary(
        string='Monetary Amount',
        currency_field='currency_id',
        help='Currency-aware amount'
    )
    
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        default=lambda self: self.env.company.currency_id
    )
    
    example_handle = fields.Integer(
        string='Sequence Handle',
        help='Drag-and-drop ordering handle'
    )
    
    example_statinfo = fields.Integer(
        string='Statistic Value',
        compute='_compute_statinfo',
        help='KPI/statistic display value'
    )
    
    # ========================================
    # SELECTION & BOOLEAN FIELDS
    # ========================================
    
    example_selection = fields.Selection(
        [
            ('option_1', 'First Option'),
            ('option_2', 'Second Option'),
            ('option_3', 'Third Option'),
        ],
        string='Selection Dropdown',
        default='option_1',
        help='Standard dropdown selection'
    )
    
    example_selection_radio = fields.Selection(
        [
            ('radio_1', 'Radio Option 1'),
            ('radio_2', 'Radio Option 2'),
            ('radio_3', 'Radio Option 3'),
        ],
        string='Radio Buttons',
        help='Selection shown as radio buttons'
    )
    
    example_selection_badge = fields.Selection(
        [
            ('badge_info', 'Info'),
            ('badge_success', 'Success'),
            ('badge_warning', 'Warning'),
            ('badge_danger', 'Danger'),
        ],
        string='Badge Selection',
        help='Selection shown as colored badges'
    )
    
    example_label_selection = fields.Selection(
        [
            ('label_1', 'Label One'),
            ('label_2', 'Label Two'),
        ],
        string='Label Display',
        help='Selection displayed as label'
    )
    
    example_boolean_checkbox = fields.Boolean(
        string='Standard Checkbox',
        default=False,
        help='Standard boolean checkbox'
    )
    
    example_boolean_toggle = fields.Boolean(
        string='Toggle Switch',
        default=False,
        help='Boolean shown as toggle switch'
    )
    
    example_boolean_favorite = fields.Boolean(
        string='Favorite Star',
        default=False,
        help='Boolean shown as star icon'
    )
    
    example_boolean_icon = fields.Boolean(
        string='Icon Boolean',
        default=False,
        help='Boolean with icon display (checkmark/cross)'
    )
    
    example_upgrade_boolean = fields.Boolean(
        string='Upgrade Feature',
        default=False,
        help='Boolean for upgrade/premium features'
    )
    
    example_priority = fields.Selection(
        [('0', 'Low'), ('1', 'Normal'), ('2', 'High'), ('3', 'Urgent')],
        string='Priority Stars',
        default='0',
        help='Priority shown as star rating'
    )
    
    example_kanban_state = fields.Selection(
        [('normal', 'In Progress'), ('done', 'Ready'), ('blocked', 'Blocked')],
        string='Kanban State',
        default='normal',
        help='Traffic light indicators'
    )
    
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('in_progress', 'In Progress'),
            ('done', 'Done'),
            ('cancelled', 'Cancelled'),
        ],
        string='Status',
        default='draft',
        required=True,
        tracking=True,
        help='Workflow state of the record'
    )
    
    # ========================================
    # DATE & TIME FIELDS
    # ========================================
    
    example_date = fields.Date(
        string='Date',
        default=fields.Date.today,
        help='Simple date field'
    )
    
    example_datetime = fields.Datetime(
        string='Date & Time',
        default=fields.Datetime.now,
        help='Date and time field'
    )
    
    example_date_start = fields.Date(
        string='Start Date',
        help='Start date for gantt/cohort views'
    )
    
    example_date_end = fields.Date(
        string='End Date',
        help='End date for gantt/cohort views'
    )
    
    example_deadline = fields.Datetime(
        string='Deadline',
        help='Deadline with remaining days display'
    )
    
    example_time = fields.Float(
        string='Time Duration',
        help='Time duration in hours (float_time widget)'
    )
    
    # ========================================
    # RELATIONAL FIELDS
    # ========================================
    
    example_company = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
        help='Many2one to company'
    )
    
    example_user = fields.Many2one(
        'res.users',
        string='Assigned User',
        default=lambda self: self.env.user,
        tracking=True,
        help='Many2one with avatar display'
    )
    
    example_partner = fields.Many2one(
        'res.partner',
        string='Related Partner',
        help='Many2one for map view'
    )
    
    example_lines = fields.One2many(
        'example.record.line',
        'parent_record_id',
        string='Child Line Items',
        help='One2many relationship example'
    )
    
    example_total_lines = fields.Integer(
        string='Total Lines',
        compute='_compute_total_lines',
        store=True,
        help='Count of child lines'
    )
    
    example_tags = fields.Many2many(
        'example.tag',
        string='Tags',
        help='Many2many tags with colors'
    )
    
    example_categories = fields.Many2many(
        'example.tag',
        'example_record_category_rel',
        'record_id',
        'tag_id',
        string='Categories',
        help='Many2many checkboxes example'
    )
    
    example_users = fields.Many2many(
        'res.users',
        string='Team Members',
        help='Many2many users with avatars'
    )
    
    example_attachment = fields.Many2many(
        'ir.attachment',
        string='Attachments',
        help='File attachments'
    )
    
    # ========================================
    # BINARY & IMAGE FIELDS
    # ========================================
    
    example_color_picker = fields.Integer(
        string='Color Picker',
        help='Color picker widget (stores as integer)'
    )
    
    example_ribbon = fields.Char(
        string='Ribbon Text',
        help='Text for ribbon widget in form header'
    )
    
    example_image = fields.Binary(
        string='Main Image',
        help='Image with preview and upload'
    )
    
    example_contact_image = fields.Binary(
        string='Contact Photo',
        help='Image optimized for contact photos'
    )
    
    example_x2_many_image = fields.Binary(
        string='List Image',
        help='Image for one2many/many2many lists'
    )
    
    example_binary_file = fields.Binary(
        string='File Upload',
        help='Generic file upload'
    )
    
    example_pdf_viewer = fields.Binary(
        string='PDF Document',
        help='PDF with inline viewer'
    )
    
    example_signature = fields.Binary(
        string='Digital Signature',
        help='Signature capture widget'
    )
    
    example_image_preview = fields.Binary(
        string='Image Preview',
        help='Image with enhanced preview'
    )
    
    # ========================================
    # COMPUTED FIELDS
    # ========================================
    
    @api.depends('example_lines')
    def _compute_total_lines(self):
        """Compute the total number of child lines."""
        for record in self:
            record.example_total_lines = len(record.example_lines)
    
    @api.depends('example_integer', 'example_float')
    def _compute_statinfo(self):
        """Compute statinfo value for button box."""
        for record in self:
            if not record.example_statinfo:
                record.example_statinfo = int(record.example_integer + record.example_float)
    
    # ========================================
    # CONSTRAINTS & VALIDATIONS
    # ========================================
    
    @api.constrains('example_percentage', 'example_progressbar')
    def _check_percentage_range(self):
        """Ensure percentage fields are within valid range."""
        for record in self:
            if not (0 <= record.example_percentage <= 100):
                raise ValidationError(_("Percentage must be between 0 and 100"))
            if not (0 <= record.example_progressbar <= 100):
                raise ValidationError(_("Progress bar must be between 0 and 100"))
    
    @api.constrains('example_email')
    def _check_email_format(self):
        """Validate email format."""
        for record in self:
            if record.example_email and '@' not in record.example_email:
                raise ValidationError(_("Invalid email format"))
    
    # ========================================
    # ONCHANGE METHODS
    # ========================================
    
    @api.onchange('example_integer')
    def _onchange_integer(self):
        """Auto-update float when integer changes."""
        if self.example_integer:
            self.example_float = float(self.example_integer) * 1.5
    
    @api.onchange('state')
    def _onchange_state(self):
        """Update progress based on state."""
        state_progress = {
            'draft': 0.0,
            'in_progress': 50.0,
            'done': 100.0,
            'cancelled': 0.0,
        }
        self.example_progressbar = state_progress.get(self.state, 0.0)
    
    # ========================================
    # ORM METHOD OVERRIDES
    # ========================================
    
    @api.model_create_multi
    def create(self, vals_list):
        """Override create to add custom logic on record creation."""
        # Pre-creation logic
        for vals in vals_list:
            if 'example_name' not in vals:
                vals['example_name'] = _('New Record')
        
        # Call parent create method
        records = super().create(vals_list)
        
        # Post-creation logic with formatted log
        for record in records:
            if record.example_boolean_checkbox:
                record.message_post(body=Markup(
                    '<div class="o_mail_notification">'
                    '<i class="fa fa-check-circle text-success"></i> '
                    '<strong>Record Created</strong><br/>'
                    'Checkbox was enabled during creation'
                    '</div>'
                ))
        
        return records
    
    def write(self, vals):
        """Override write to add custom logic on record update."""
        # Pre-write validation
        if 'state' in vals and vals['state'] == 'done':
            for record in self:
                if not record.example_description:
                    raise UserError(_("Description is required before marking as complete"))
        
        # Call parent write method
        result = super().write(vals)
        
        # Post-write logic with formatted log
        if 'state' in vals:
            for record in self:
                state_labels = {
                    'draft': ('<i class="fa fa-pencil text-muted"></i>', 'Draft', 'text-muted'),
                    'in_progress': ('<i class="fa fa-spinner text-warning"></i>', 'In Progress', 'text-warning'),
                    'done': ('<i class="fa fa-check-circle text-success"></i>', 'Completed', 'text-success'),
                    'cancelled': ('<i class="fa fa-ban text-danger"></i>', 'Cancelled', 'text-danger'),
                }
                icon, label, color = state_labels.get(record.state, ('', record.state, ''))
                record.message_post(body=Markup(
                    f'<div class="o_mail_notification">'
                    f'{icon} <strong class="{color}">Status Changed</strong><br/>'
                    f'New status: <span class="badge {color}">{escape(label)}</span>'
                    f'</div>'
                ))
        
        return result
    
    def unlink(self):
        """Override unlink to prevent deletion of completed records."""
        for record in self:
            if record.state == 'done':
                raise UserError(_("Cannot delete completed record: %s") % record.example_name)
        
        return super().unlink()
