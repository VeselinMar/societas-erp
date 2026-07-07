from odoo import fields, models

class BoardPosition(models.Model):
    _name = "societas.board.position"
    _description = "Board Position"

    board_id = fields.Many2one(
        "societas.board",
        required=True,
    )

    member_id = fields.Many2one(
        "societas.member",
        required=True,
    )

    role = fields.Selection([
        ("chair", "Chair"),
        ("vice_chair", "Vice Chair"),
        ("secretary", "Secretary"),
        ("treasurer", "Treasurer"),
        ("member", "Board Member"),
    ], required=True
    )

    start_date = fields.Date(required=True)
    end_date = fields.Date()