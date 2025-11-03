# -*- coding: utf-8 -*-
# from odoo import http


# class synvio_examples(http.Controller):
#     @http.route('/synvio_examples/synvio_examples', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/synvio_examples/synvio_examples/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('synvio_examples.listing', {
#             'root': '/synvio_examples/synvio_examples',
#             'objects': http.request.env['synvio_examples.synvio_examples'].search([]),
#         })

#     @http.route('/synvio_examples/synvio_examples/objects/<model("synvio_examples.synvio_examples"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('synvio_examples.object', {
#             'object': obj
#         })

