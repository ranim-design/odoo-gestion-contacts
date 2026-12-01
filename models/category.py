from odoo import models, fields


class Category(models.Model):
    _name = 'mon_module.category'
    _description = 'Categories des contacts'

    name = fields.Char(string='Nom de la categorie', required=True)
    description = fields.Text(string='Description')

    contact_ids = fields.One2many(
        'mon_module.contact',
        'category_id',
        string='Contacts'
    )

    def telecharger_categories_pdf(self):
        return self.env.ref(
            'mon_module.action_report_categories'
        ).report_action(
            self.env['mon_module.category'].search([], order='name')
        )
