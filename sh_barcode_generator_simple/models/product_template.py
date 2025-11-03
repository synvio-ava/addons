# -*- coding: utf-8 -*-
# Copyright (C) Softhealer Technologies.

from . import sh_barcode
import base64
import werkzeug.exceptions
from odoo import fields, models



class ProductTemplate(models.Model):
    _inherit = 'product.template'

    sh_product_barcode_img = fields.Binary(
        string="Barcode Image", readonly=True)

    def action_generate_barcode_image(self):
        self.ensure_one()
        if self.barcode:
            btype = 'EAN13' if (self.barcode.isdigit() and len(self.barcode) == 13) \
                else ('EAN8' if (self.barcode.isdigit() and len(self.barcode) == 8) else 'Code128')
            img_barcode = self.env['ir.actions.report'].barcode(
                btype, self.barcode, width=500, height=90, humanreadable=0)
            self.sh_product_barcode_img = base64.b64encode(img_barcode)

    def generate_barcode_image(self, ean):
        # generate Barcode image
        try:
            btype = 'EAN13' if (ean.isdigit() and len(ean) == 13) \
                else ('EAN8' if (ean.isdigit() and len(ean) == 8) else 'Code128')
            ean_barcode = self.env['ir.actions.report'].barcode(
                btype, ean, width=500, height=90, humanreadable=0)
            if ean_barcode:
                self.sh_product_barcode_img = base64.b64encode(ean_barcode)

        except (ValueError, AttributeError):
            raise werkzeug.exceptions.HTTPException(
                description='Cannot convert into barcode.')

    def action_generate_barcode(self):
        if self:
            for rec in self:
                ean = sh_barcode.generate_ean(self.env.company.sh_barcode_type)
                rec.barcode = ean
                rec.generate_barcode_image(ean)
