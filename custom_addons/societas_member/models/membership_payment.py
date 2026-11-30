from odoo import api, fields, models
from odoo.exceptions import ValidationError


class MembershipPayment(models.Model):
    _name = "societas.membership.payment"
    _description = "Membership Payment"
    _inherit = ["mail.thread"]
    _order = "payment_date desc"

    member_id = fields.Many2one(
        "societas.member",
        string="Member",
        required=True,
        ondelete="restrict",
        index=True,
    )

    membership_period_id = fields.Many2one(
        "societas.membership_period",
        string="Membership Period",
        required=True,
        ondelete="restrict",
    )

    payment_year = fields.Integer(
        string="Payment Year",
        required=True,
        default=lambda self: fields.Date.today().year,
        index=True,
    )

    payment_date = fields.Date(
        string="Payment Date",
        required=True,
        default=fields.Date.today,
    )

    currency_id = fields.Many2one(
        "res.currency",
        string="Currency",
        default=lambda self: self.env.company.currency_id,
        required=True,
    )

    amount = fields.Monetary(
        string="Paid Amount",
        required=True,
        currency_field="currency_id",
    )

    expected_amount = fields.Monetary(
        string="Expected Amount",
        compute="_compute_expected_amount",
        currency_field="currency_id",
    )

    state = fields.Selection(
        [
            ("pending", "Pending"),
            ("paid", "Paid"),
            ("cancelled", "Cancelled"),
        ],
        string="Payment Status",
        default="pending",
        required=True,
        tracking=True,
    )

    @api.depends(
        "payment_year",
        "membership_period_id.start_date",
        "membership_period_id.annual_fee",
    )
    def _compute_expected_amount(self):
        for payment in self:
            period = payment.membership_period_id

            if not period or not period.start_date:
                payment.expected_amount = 0
                continue

            if payment.payment_year == period.start_date.year:
                months = 13 - period.start_date.month
                payment.expected_amount = (
                    period.annual_fee * months / 12
                )
            else:
                payment.expected_amount = period.annual_fee

    @api.constrains("amount", "payment_year")
    def _check_payment_values(self):
        for payment in self:
            if payment.amount <= 0:
                raise ValidationError(
                    "Payment amount must be greater than zero."
                )

            if payment.payment_year < 2000:
                raise ValidationError(
                    "Invalid payment year."
                )

    @api.constrains("member_id", "membership_period_id")
    def _check_member_period(self):
        for payment in self:
            if payment.membership_period_id.member_id != payment.member_id:
                raise ValidationError(
                    "The membership period must belong to the selected member."
                )

    _sql_constraints = [
        (
            "unique_member_payment_year",
            "UNIQUE(member_id, payment_year)",
            "A member can only have one payment record per year.",
        ),
    ]

    def write(self, vals):
        if not self.env.user.has_group("base.group_system"):
            raise ValidationError(
                "Payment records cannot be modified after creation."
            )
        return super().write(vals)

    def unlink(self):
        if not self.env.user.has_group("base.group_system"):
            raise ValidationError(
                "Only administrators can delete payment records."
            )
        return super().unlink()
