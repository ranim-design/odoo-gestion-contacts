from odoo import models


class ContactReport(models.AbstractModel):
    _name = 'report.mon_module.report_contact_document'
    _description = 'Rapport de tous les contacts'

    def _get_report_values(self, docids, data=None):
        contacts = self.env['mon_module.contact'].search(
            [],
            order='id'
        )

        return {
            'doc_ids': contacts.ids,
            'doc_model': 'mon_module.contact',
            'docs': contacts,
        }


class CategoryReport(models.AbstractModel):
    _name = 'report.mon_module.report_category_document'
    _description = 'Rapport des contacts par categorie'

    def _get_report_values(self, docids, data=None):
        categories = self.env['mon_module.category'].search(
            [],
            order='name'
        )

        return {
            'doc_ids': categories.ids,
            'doc_model': 'mon_module.category',
            'docs': categories,
        }