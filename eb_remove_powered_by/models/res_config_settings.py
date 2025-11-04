# -*- coding: utf-8 -*-

import logging

from odoo import api, fields, models

_logger = logging.getLogger(__name__)


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    powered_by_remove = fields.Boolean(
        string="Remove Powered by Odoo",
        config_parameter="custom.powered_by_remove"
    )
    powered_by_replace = fields.Boolean(
        string="Replace Powered by Odoo",
        config_parameter="custom.powered_by_replace"
    )
    powered_by_text = fields.Char(
        string="Custom Powered By Text",
        config_parameter="custom.powered_by_text"
    )

    @api.onchange('powered_by_remove')
    def _onchange_powered_by_remove(self):
        if self.powered_by_remove:
            self.powered_by_replace = False

    @api.onchange('powered_by_replace')
    def _onchange_powered_by_replace(self):
        if self.powered_by_replace:
            self.powered_by_remove = False
