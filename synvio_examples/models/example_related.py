# -*- coding: utf-8 -*-
"""
Related Models for Example Module
Demonstrates One2many and Many2many relationships
"""

from odoo import models, fields, api, _


class ExampleRecordLine(models.Model):
    """
    Child model for One2Many relationship demonstration.
    Shows how to create line items/child records related to a parent.
    """
    _name = 'example.record.line'
    _description = 'Example Record Line Item'
    _order = 'sequence, id'
    
    parent_record_id = fields.Many2one(
        'example.record',
        string='Parent Record',
        required=True,
        ondelete='cascade',
        help='Reference to parent example record'
    )
    
    sequence = fields.Integer(
        string='Sequence',
        default=10,
        help='Order of line items (drag-and-drop with handle widget)'
    )
    
    line_description = fields.Char(
        string='Line Description',
        required=True,
        help='What this line item represents'
    )
    
    line_quantity = fields.Float(
        string='Quantity',
        default=1.0,
        digits=(12, 2),
        help='Quantity for this line'
    )
    
    line_unit_price = fields.Float(
        string='Unit Price',
        digits=(12, 2),
        help='Price per unit'
    )
    
    line_total = fields.Float(
        string='Total Amount',
        compute='_compute_line_total',
        store=True,
        digits=(12, 2),
        help='Automatically calculated: Quantity × Unit Price'
    )
    
    @api.depends('line_quantity', 'line_unit_price')
    def _compute_line_total(self):
        """Calculate line total amount."""
        for line in self:
            line.line_total = line.line_quantity * line.line_unit_price


class ExampleTag(models.Model):
    """
    Simple model for Many2Many relationship demonstration.
    Shows colored tags that can be assigned to multiple records.
    """
    _name = 'example.tag'
    _description = 'Example Tag'
    _order = 'name'
    
    name = fields.Char(
        string='Tag Name',
        required=True,
        help='Name of the tag'
    )
    
    color = fields.Integer(
        string='Color',
        default=0,
        help='Color indicator for tags (0-11 in Odoo color palette)'
    )
