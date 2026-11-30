from odoo import fields, models


class SocietasDepartment(models.Model):
    _name = "societas.department"
    _description = "Department"
    _order = "name"

    name = fields.Char(required=True)

    description = fields.Text()

    member_ids = fields.Many2many(
        "societas.member",
        string="Members",
    )

    active = fields.Boolean(default=True)
