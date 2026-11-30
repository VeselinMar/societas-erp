{
    'name': "Societas Members",
    'version': '18.0.1.0',
    'description': "Manage Societas Bulgarica members, memberships, skills, board, and organizational participation.",
    'author': "Veselin",
    'maintainer': "Veselin",
    'summary': "Detailed list of organization members",
    'category': "administration",
    'website': "https://societasbulgarica.org/",
    'license': "LGPL-3",
    'sequence': 1,
    'data': [
        "security/security_groups.xml",
        "security/ir.model.access.csv",

        'views/member_views.xml',
        'views/membership_type_views.xml',
        'views/membership_period_views.xml',
        'views/membership_payment_views.xml',
        'views/board_views.xml',
        'views/department_views.xml',
        'views/skills_views.xml',
        'views/interests_views.xml',
        'views/menu_views.xml',
        ],

    'depends': [
        'base',
        'mail',
    ],

    'application': True,
    'installable': True,
    'auto_install': False,
}
