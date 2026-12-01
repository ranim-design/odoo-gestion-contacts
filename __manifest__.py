
{
    'name': 'Gestion des contacts',
    'version': '1.0',
    'summary': 'Module de gestion des contacts',
    'category': 'Contacts',
    'author': 'Ranim',
    'depends': ['base'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/contact_views.xml',
        'views/category_views.xml',
        'views/dashboard_views.xml',
        'reports/contact_report.xml',
        'reports/category_report.xml',
    ],
    'installable': True,
    'application': True,
}
