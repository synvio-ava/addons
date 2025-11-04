from odoo import fields, models, api

class ResCompany(models.Model):
    _inherit = 'res.company'

    powered_by_email_footer_remove = fields.Char(string="Custom Email Footer Text", compute="_compute_powered_by_settings")
    powered_by_email_footer_replace = fields.Char(string="Custom Email Footer Text", compute="_compute_powered_by_settings")
    powered_by_email_footer_text = fields.Char(string="Custom Email Footer Text", compute="_compute_powered_by_settings")

    @api.depends()
    def _compute_powered_by_settings(self):
        params = self.env['ir.config_parameter'].sudo()
        for res in self:
            res.powered_by_email_footer_remove = params.get_param("custom.powered_by_remove", False)
            res.powered_by_email_footer_replace = params.get_param("custom.powered_by_replace", False)
            res.powered_by_email_footer_text = params.get_param("custom.powered_by_text", "")
