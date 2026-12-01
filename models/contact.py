
from odoo import models, fields


class Contact(models.Model):
    _name = 'mon_module.contact'
    _description = 'Gestion des contacts'

    name = fields.Char(string='Nom', required=True)
    email = fields.Char(string='Email')
    phone = fields.Char(string='Telephone')
    address = fields.Char(string='Adresse')

    category_id = fields.Many2one(
        'mon_module.category',
        string='Categorie'
    )

    related_contact_ids = fields.Many2many(
        'mon_module.contact',
        'contact_relation_rel',
        'contact_id',
        'related_contact_id',
        string='Contacts liés'
    )

    def ajouter_contact(self):
        return self.create({
            'name': 'Nouveau contact',
        })

    def modifier_contact(self):
        self.write({
            'name': 'Nom modifie',
        })

    def supprimer_contact(self):
        self.unlink()


    def telecharger_liste_pdf(self):
        return self.env.ref(
            'mon_module.action_report_contacts'
        ).report_action(
            self.env['mon_module.contact'].search([])
        )
