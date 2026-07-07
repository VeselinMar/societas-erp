from odoo import models, fields

class SocietasInterest(models.Model):
    _name = "societas.interest"
    _description = "Member Interest"

    name = fields.Char(required=True)