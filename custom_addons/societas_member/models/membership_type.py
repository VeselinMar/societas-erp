from odoo import models, fields

class MembershipType(models.Model):
    _name = 'societas.membership_type'
    _description = 'Membership Type'
    _order = "name"

    name = fields.Char(required=True)

    code = fields.Selection([
        ("student", "Student"),
        ("regular", "Regular"),
        ("partner", "Partner"),
        ("honorary", "Honorary"),
        ("supporting", "Supporting"),
    ], required=True)

    annual_fee = fields.Monetary(
        string="Annual Fee",
        required=True,
        currency_field="currency_id",
        )
    
    currency_id = fields.Many2one(
        "res.currency",
        default=lambda self: self.env.company.currency_id,
        required=True,
    )

    active = fields.Boolean(default=True)

    _sql_constraints = [
        (
            "membership_type_code_unique",
            "UNIQUE(code)",
            "A membership type with this code already exists.",
        ),
    ]
