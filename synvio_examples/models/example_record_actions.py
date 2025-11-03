# -*- coding: utf-8 -*-
"""
Button Actions and Workflow Methods
Demonstrates all types of button actions and notifications in Odoo
"""

from odoo import models, fields, api, _
from markupsafe import Markup, escape


class ExampleRecordActions(models.Model):
    """
    Button actions demonstrating:
    - Workflow state transitions
    - Notification examples (success, info, warning, danger)
    - Window actions (popup vs full screen)
    - Form reloading and navigation
    """
    _inherit = 'example.record'
    
    # ========================================
    # WORKFLOW BUTTON ACTIONS
    # ========================================
    
    def action_set_draft(self):
        """Set state to Draft - demonstrates simple state change with auto-reload."""
        self.state = 'draft'
        self.message_post(body=Markup(
            '<div class="alert alert-info">'
            '<i class="fa fa-pencil"></i> '
            '<strong>Status Reset</strong><br/>'
            'Record returned to <span class="badge badge-secondary">Draft</span> status'
            '</div>'
        ))
        return True  # Auto-reload form view
    
    def action_start_progress(self):
        """Start processing - change state to In Progress."""
        self.state = 'in_progress'
        self.message_post(body=Markup(
            '<div class="alert alert-warning">'
            '<i class="fa fa-spinner fa-spin"></i> '
            '<strong>Processing Started</strong><br/>'
            f'Record <em>{escape(self.example_name)}</em> is now being processed'
            '</div>'
        ))
        return True  # Auto-reload form view
    
    def action_mark_complete(self):
        """Mark record as completed with validation."""
        if not self.example_description:
            # Show validation error notification
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': _('Validation Error'),
                    'message': _('Please add a description before completing the record'),
                    'type': 'danger',
                    'sticky': True,
                }
            }
        
        self.state = 'done'
        self.message_post(body=Markup(
            '<div class="alert alert-success">'
            '<i class="fa fa-check-circle"></i> '
            '<strong>🎉 Record Completed!</strong><br/>'
            f'<em>{escape(self.example_name)}</em> has been successfully marked as complete.<br/>'
            f'<small class="text-muted">Completed by {escape(self.env.user.name)}</small>'
            '</div>'
        ))
        return True  # Auto-reload form view
    
    def action_cancel(self):
        """Cancel the record."""
        self.state = 'cancelled'
        self.message_post(body=Markup(
            '<div class="alert alert-danger">'
            '<i class="fa fa-ban"></i> '
            '<strong>Record Cancelled</strong><br/>'
            f'<em>{escape(self.example_name)}</em> has been cancelled and will not be processed.<br/>'
            f'<small class="text-muted">Cancelled by {escape(self.env.user.name)}</small>'
            '</div>'
        ))
        return True  # Auto-reload form view
    
    # ========================================
    # UTILITY BUTTON ACTIONS
    # ========================================
    
    def action_duplicate_record(self):
        """Create a duplicate of this record with notification."""
        new_record = self.copy({'example_name': f"{self.example_name} (Copy)"})
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Record Duplicated'),
                'message': _('A copy has been created: %s') % new_record.example_name,
                'type': 'success',
                'sticky': False,
                'next': {
                    'type': 'ir.actions.act_window',
                    'res_model': 'example.record',
                    'res_id': new_record.id,
                    'view_mode': 'form',
                    'target': 'current',
                    'views': [(False, 'form')],
                },
            }
        }
    
    def action_open_related_company(self):
        """Open the related company in a popup dialog."""
        if not self.example_company:
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': _('No Company Selected'),
                    'message': _('Please select a company first'),
                    'type': 'warning',
                    'sticky': True,
                }
            }
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Opening Company'),
                'message': _('Loading company details: %s') % self.example_company.name,
                'type': 'info',
                'sticky': False,
                'next': {
                    'type': 'ir.actions.act_window',
                    'res_model': 'res.company',
                    'res_id': self.example_company.id,
                    'view_mode': 'form',
                    'target': 'new',
                    'views': [(False, 'form')],
                },
            }
        }
    
    def action_toggle_checkbox(self):
        """Toggle the checkbox field with formatted log."""
        self.example_boolean_checkbox = not self.example_boolean_checkbox
        status = 'checked' if self.example_boolean_checkbox else 'unchecked'
        icon = 'fa-check-square-o text-success' if self.example_boolean_checkbox else 'fa-square-o text-muted'
        self.message_post(body=Markup(
            f'<div class="o_mail_notification">'
            f'<i class="fa {icon}"></i> '
            f'<strong>Checkbox Toggled</strong><br/>'
            f'Checkbox is now <span class="badge badge-info">{escape(status)}</span>'
            f'</div>'
        ))
        return True  # Auto-reload form view
    
    def action_reset_all_fields(self):
        """Reset all example fields to default values."""
        self.write({
            'example_integer': 0,
            'example_float': 0.0,
            'example_percentage': 0.0,
            'example_selection': 'option_1',
            'example_boolean_checkbox': False,
            'example_date': fields.Date.today(),
        })
        self.message_post(body=Markup(
            '<div class="alert alert-warning">'
            '<i class="fa fa-refresh"></i> '
            '<strong>⚠️ Fields Reset</strong><br/>'
            'All example fields have been reset to their default values.<br/>'
            '<ul class="mb-0">'
            '<li>Integer: 0</li>'
            '<li>Float: 0.0</li>'
            '<li>Percentage: 0.0</li>'
            '<li>Selection: Option 1</li>'
            '<li>Checkbox: Unchecked</li>'
            f'<li>Date: {escape(str(fields.Date.today()))}</li>'
            '</ul>'
            '<small class="text-danger">This action cannot be undone.</small>'
            '</div>'
        ))
        return True  # Auto-reload form view
    
    # ========================================
    # NOTIFICATION DEMONSTRATION ACTIONS
    # ========================================
    
    def action_show_rainbow_effect(self):
        """Demonstrate rainbow effect notification for celebrations."""
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('🌈 Achievement Unlocked!'),
                'message': _('You discovered the rainbow effect! This is used for celebrations and achievements.'),
                'type': 'success',
                'sticky': False,
            }
        }
    
    def action_show_sticky_notification(self):
        """Demonstrate sticky notification that stays until dismissed."""
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('📌 Important Notice'),
                'message': _('This is a STICKY notification. It will remain visible until you manually close it by clicking the X button.'),
                'type': 'info',
                'sticky': True,
            }
        }
    
    def action_show_multi_line_notification(self):
        """Demonstrate notification with HTML formatted content."""
        html_message = _('''
            <ul>
                <li><strong>Success:</strong> Green notifications for positive actions</li>
                <li><strong>Info:</strong> Blue notifications for informational messages</li>
                <li><strong>Warning:</strong> Orange notifications for warnings</li>
                <li><strong>Danger:</strong> Red notifications for errors</li>
            </ul>
        ''')
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('📚 Notification Types Guide'),
                'message': html_message,
                'type': 'info',
                'sticky': True,
            }
        }
    
    def action_show_notification_with_links(self):
        """Demonstrate notification with clickable hyperlinks."""
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('🔗 Notification with Links'),
                'message': _('Check out the <a href="https://www.odoo.com/documentation" target="_blank">Odoo Documentation</a> for more info!'),
                'type': 'info',
                'sticky': False,
            }
        }
    
    def action_notification_chain(self):
        """Demonstrate notification with chained action (navigation after notification)."""
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('🔄 Chained Action'),
                'message': _('This notification will show, then automatically navigate to the list view'),
                'type': 'info',
                'sticky': False,
                'next': {
                    'type': 'ir.actions.act_window',
                    'name': _('All Example Records'),
                    'res_model': 'example.record',
                    'view_mode': 'list,form',
                    'target': 'current',
                    'views': [(False, 'list'), (False, 'form')],
                }
            }
        }
    
    def action_show_counter_notification(self):
        """Demonstrate dynamic notification with database statistics."""
        total_records = self.env['example.record'].search_count([])
        draft_records = self.env['example.record'].search_count([('state', '=', 'draft')])
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('📊 Statistics'),
                'message': _('Total Records: %s | Draft Records: %s') % (total_records, draft_records),
                'type': 'info',
                'sticky': False,
            }
        }
    
    def action_conditional_notification(self):
        """Show different notifications based on current record state."""
        notification_config = {
            'draft': {
                'title': _('📝 Draft Mode'),
                'message': _('This record is in draft state. Click "Start Processing" to begin.'),
                'type': 'info',
            },
            'in_progress': {
                'title': _('⚙️ Processing'),
                'message': _('This record is currently being processed. Progress: %s%%') % int(self.example_progressbar),
                'type': 'warning',
            },
            'done': {
                'title': _('✅ Completed'),
                'message': _('This record has been successfully completed!'),
                'type': 'success',
            },
            'cancelled': {
                'title': _('❌ Cancelled'),
                'message': _('This record was cancelled and requires attention.'),
                'type': 'danger',
            },
        }
        
        config = notification_config.get(self.state, notification_config['draft'])
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': config['title'],
                'message': config['message'],
                'type': config['type'],
                'sticky': False,
            }
        }
    
    # ========================================
    # WINDOW ACTION DEMONSTRATIONS
    # ========================================
    
    def action_open_record_popup(self):
        """Open current record in a popup dialog (target='new')."""
        return {
            'type': 'ir.actions.act_window',
            'name': _('Record Details (Popup)'),
            'res_model': 'example.record',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'new',
            'views': [(False, 'form')],
        }
    
    def action_open_record_fullscreen(self):
        """Open current record in full screen (target='current')."""
        return {
            'type': 'ir.actions.act_window',
            'name': _('Record Details (Full Screen)'),
            'res_model': 'example.record',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'current',
            'views': [(False, 'form')],
        }
    
    # ========================================
    # SERVER ACTIONS
    # ========================================
    
    @api.model
    def action_open_all_records(self):
        """Server action to open all records in list view."""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Example Records',
            'res_model': 'example.record',
            'view_mode': 'list,form',
            'view_type': 'list',
            'context': {},
        }
