from odoo import fields, models


class SocietasInterest(models.Model):
    _name = "societas.interest"
    _description = "Member Interest"
    _order = "name"

    name = fields.Char(required=True)
