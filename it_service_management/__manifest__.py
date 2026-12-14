{
    'name': 'IT Service Management',
    'version': '20.0.1.0.0',
    'category': 'Services/IT',
    'summary': 'Manage IT support tickets and requests',
    'description': """
        IT Service Management
        =====================
        Manage IT support tickets, assignments,
        priorities and ticket status.
    """,
    'author': 'Dildar Muhammad',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'data/it_ticket_sequence.xml',
        'views/it_ticket_views.xml',
    ],
    'installable': True,
    'application': True,
}
