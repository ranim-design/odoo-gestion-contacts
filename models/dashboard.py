
from odoo import models, fields, api


class ContactDashboard(models.TransientModel):
    _name = 'mon_module.contact.dashboard'
    _description = 'Tableau de bord des contacts'

    total_contacts = fields.Integer(
        string='Total des contacts',
        compute='_compute_statistics'
    )

    contacts_with_category = fields.Integer(
        string='Contacts avec categorie',
        compute='_compute_statistics'
    )

    contacts_without_category = fields.Integer(
        string='Contacts sans categorie',
        compute='_compute_statistics'
    )

    total_categories = fields.Integer(
        string='Total des categories',
        compute='_compute_statistics'
    )

    @api.depends()
    def _compute_statistics(self):
        Contact = self.env['mon_module.contact']
        Category = self.env['mon_module.category']

        for record in self:
            record.total_contacts = Contact.search_count([])

            record.contacts_with_category = Contact.search_count([
                ('category_id', '!=', False)
            ])

            record.contacts_without_category = Contact.search_count([
                ('category_id', '=', False)
            ])

            record.total_categories = Category.search_count([])
