from odoo import fields, models


class SocietasSkill(models.Model):
    _name = "societas.skill"
    _description = "Member Skill"
    _order = "name"

    name = fields.Char(required=True)
