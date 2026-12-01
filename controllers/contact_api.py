from odoo import http
from odoo.http import request
class ContactAPI(http.Controller):

    # GET : récupérer la liste des contacts
    @http.route(
        '/api/contacts',
        type='http',
        auth='user',
        methods=['GET'],
        csrf=False
    )
    def get_contacts(self, **kwargs):

        contacts = request.env['mon_module.contact'].search_read(
            [],
            ['id', 'name', 'email', 'phone', 'address',
             'category_id', 'related_contact_ids']
        )

        return request.make_json_response({
            'success': True,
            'contacts': contacts
        })

    # POST : ajouter un nouveau contact
    @http.route(
        '/api/contacts',
        type='http',
        auth='user',
        methods=['POST'],
        csrf=False
    )
    def create_contact(self, **kwargs):

        data = request.httprequest.get_json(silent=True)

        if not isinstance(data, dict) or not data.get('name'):
            return request.make_json_response({
                'success': False,
                'message': 'Le nom du contact est obligatoire.'
            }, status=400)

        contact = request.env['mon_module.contact'].create({
            'name': data.get('name'),
            'email': data.get('email'),
            'phone': data.get('phone'),
            'address': data.get('address'),
        })

        return request.make_json_response({
            'success': True,
            'message': 'Contact créé avec succès.',
            'contact_id': contact.id
        }, status=201)
