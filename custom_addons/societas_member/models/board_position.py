from odoo import fields, models, api
from odoo.exceptions import ValidationError


class BoardPosition(models.Model):
    _name = "societas.board.position"
    _description = "Board Position"
    _order = "start_date desc"

    board_id = fields.Many2one(
        "societas.board",
        required=True,
        ondelete="restrict",
    )

    member_id = fields.Many2one(
        "societas.member",
        required=True,
        ondelete="restrict",
    )

    role = fields.Selection([
        ("chair", "Chair"),
        ("vice_chair", "Vice Chair"),
        ("secretary", "Secretary"),
        ("treasurer", "Treasurer"),
        ("member", "Board Member"),
    ], required=True)

    start_date = fields.Date(required=True)

    end_date = fields.Date()

    @api.constrains("start_date", "end_date")
    def _check_dates(self):
        for record in self:
            if record.end_date and record.end_date < record.start_date:
                raise ValidationError(
                    "End date cannot be before start date."
                )
