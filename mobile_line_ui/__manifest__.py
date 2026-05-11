# -*- coding: utf-8 -*-
{
    'name': 'Mobile Line UI (Sale & Purchase)',
    'version': '18.0.1.0.0',
    'category': 'Sales/Purchase',
    'summary': 'Polished mobile UI for sale and purchase order line forms in Odoo 18',
    'description': """
Mobile Line UI improves the embedded line editor on small screens for:

- **Sales orders** — product, quantity, unit price, discount, taxes, lead time, description.
- **Purchase orders** — product, quantity, UoM, price, taxes, planned date, and related fields.

Features include bottom-sheet style dialogs, card-based field groups, clearer labels,
and visual emphasis on key numeric fields—without replacing Odoo’s standard models or workflows.
    """,
    'author': "Idalis Nguyen",
    'website': 'https://www.odoo.com/apps',
    'license': 'LGPL-3',
    'price': 29.0,
    'currency': 'USD',
    'images': [
        'static/description/Theme.png',
    ],
    'depends': ['sale_management', 'purchase'],
    'data': [
        'views/line_form_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'mobile_line_ui/static/src/scss/mobile_line.scss',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}
