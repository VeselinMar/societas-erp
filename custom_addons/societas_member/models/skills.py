from odoo import models, fields

class SocietasSkill(models.Model):
    _name = "societas.skill"
    _description = "Member Skill"


    name = fields.Char(required=True)