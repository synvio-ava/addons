{
    'name': 'Project Management Search Panel',
    'summary': 'Adds a search panel to Project → Tasks for easier filtering by Priority, Status, Tags, and Project.',
    'description': 'Extends Project tasks search view with a searchpanel for Priority, Status (Stage), Tags, and Project.',
    'version': '19.0.1.0.0',
    'category': 'Project',
    'license': 'LGPL-3',
    'author': 'Your Company',
    'website': '',
    'depends': ['project'],
    'data': [
        'views/project_task_searchpanel.xml',
    ],
    'installable': True,
    'application': False,
}
