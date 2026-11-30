from odoo import api, fields, models
from odoo.exceptions import ValidationError


class MembershipPeriod(models.Model):
    _name = "societas.membership_period"
    _description = "Membership Period"
    _order = "start_date desc"

    member_id = fields.Many2one(
        "societas.member",
        required=True,
        ondelete="cascade",
        index=True,
    )

    membership_type_id = fields.Many2one(
        "societas.membership_type",
        required=True,
        ondelete="restrict",
    )

    start_date = fields.Date(required=True)

    end_date = fields.Date()

    annual_fee = fields.Monetary(
        string="Annual Fee",
        currency_field="currency_id",
        required=True,
    )

    active = fields.Boolean(
        compute='_compute_active',
        store=True,
    )

    currency_id = fields.Many2one(
        "res.currency",
        default=lambda self: self.env.company.currency_id,
        required=True,
    )

    payment_ids = fields.One2many(
        "societas.membership.payment",
        "membership_period_id",
        string="Payments",
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("annual_fee") and vals.get("membership_type_id"):
                membership_type = self.env[
                    "societas.membership_type"
                ].browse(vals["membership_type_id"])

                vals["annual_fee"] = membership_type.annual_fee
                vals["currency_id"] = membership_type.currency_id.id

        return super().create(vals_list)

    @api.constrains("start_date", "end_date")
    def _check_dates(self):
        for record in self:
            if (
                record.start_date
                and record.end_date
                and record.end_date < record.start_date
            ):
                raise ValidationError(
                    "The membership end date cannot be before its start date."
                )

    @api.constrains("member_id", "start_date", "end_date")
    def _check_overlapping_periods(self):
        for record in self:
            domain = [
                ("id", "!=", record.id),
                ("member_id", "=", record.member_id.id),
                ("start_date", "<=", record.end_date or fields.Date.to_date("9999-12-31")),
                "|",
                ("end_date", "=", False),
                ("end_date", ">=", record.start_date),
            ]

            if self.search_count(domain):
                raise ValidationError(
                    "A member cannot have overlapping membership periods."
                )

    @api.depends("start_date", "end_date")
    def _compute_active(self):
        today = fields.Date.today()

        for record in self:
            record.active = bool(
                record.start_date
                and record.start_date <= today
                and (
                    not record.end_date
                    or record.end_date >= today
                )
            )