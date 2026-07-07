#!/bin/bash

source ~/odoo18/venv/bin/activate

python ~/odoo18/odoo-bin \
    -c ~/odoo18/odoo.conf \
    --addons-path=~/odoo18/odoo/addons,~/odoo18/addons,~/PycharmProjects/societas-erp/custom_addons