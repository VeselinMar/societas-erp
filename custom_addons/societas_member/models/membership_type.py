from odoo import models, fields, api

class MembershipType(models.Model):
    _name = 'societas.membership_type'
    _description = 'Membership Type'

    code = fields.Selection([
        ("student", "Student"),
        ("regular", "Regular"),
        ("partner", "Partner"),
        ("honorary", "Honorary"),
        ("supporting", "Supporting"),
    ], required=True)

    annual_fee = fields.Float(required=True)
    active = fields.Boolean(default=True)
    name = fields.Char(required=True)
