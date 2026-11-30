from odoo import fields, models

class Board(models.Model):
    _name = 'societas.board'
    _description = "Board"

    name = fields.Char(required=True)

    board_type = fields.Selection([
        ("student", "Student"),
        ("regular", "Regular"),
    ], required=True)

    active = fields.Boolean(default=True)

    position_ids = fields.One2many(
        "societas.board.position",
        "board_id",
        string="Positions",
    )
