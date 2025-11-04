# -*- coding: utf-8 -*-
from odoo import models, fields, api


class PosConfig(models.Model):
    _inherit = "pos.config"

    powered_by_remove = fields.Boolean(
        string="Remove Powered by Odoo", compute="_compute_powered_by_settings"

    )
    powered_by_replace = fields.Boolean(
        string="Replace Powered by Odoo", compute="_compute_powered_by_settings"

    )
    powered_by = fields.Char(
        string="Custom Powered By Text", compute="_compute_powered_by_settings"
    )

    @api.depends()
    def _compute_powered_by_settings(self):
        params = self.env['ir.config_parameter'].sudo()
        for pos in self:
            pos.powered_by_remove = params.get_param("custom.powered_by_remove", False)
            pos.powered_by_replace = params.get_param("custom.powered_by_replace", False)
            pos.powered_by = params.get_param("custom.powered_by_text", "")

    def _get_customer_display_data(self):
        res = super()._get_customer_display_data()
        res.update({
            "powered_by_remove": self.powered_by_remove,
            "powered_by_replace": self.powered_by_replace,
            "powered_by": self.powered_by,
        })
        return res