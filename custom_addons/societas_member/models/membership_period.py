from odoo import fields, models, api

class MembershipPeriod(models.Model):
    _name = 'societas.membership_period'
    _description = "Membership Period"

    member_id = fields.Many2one(
        'societas.member',
        required=True,
        ondelete='cascade',
    )

    membership_type_id = fields.Many2one(
        "societas.membership_type",
        required=True,
    )

    start_date = fields.Date(required=True)
    end_date = fields.Date()

    annual_fee = fields.Float()

    @api.depends("start_date", "end_date")
    def _compute_active(self):
        today = fields.Date.today()

        for record in self:
            record.active = (
                    record.start_date
                    and record.start_date <= today
                    and (
                            not record.end_date
                            or record.end_date >= today
                    )
            )
    active = fields.Boolean(
        compute='_compute_active',
        store=True,
    )