from odoo import api, fields, models


class SocietasMember(models.Model):
    _name = "societas.member"
    _description = "Member Profile"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "name"

    # Contact information

    name = fields.Char(
        related="partner_id.name",
        store=True,
    )

    partner_id = fields.Many2one(
        "res.partner",
        required=True,
        ondelete="restrict",
        index=True,
    )

    active = fields.Boolean(
        default=True,
        string="Archived",
    )

    # Membership

    membership_period_ids = fields.One2many(
        "societas.membership_period",
        "member_id",
        string="Membership History",
    )

    payment_ids = fields.One2many(
        "societas.membership.payment",
        "member_id",
        string="Payments",
    )

    membership_status = fields.Selection([
        ("pending", "Pending Payment"),
        ("active", "Active"),
        ("expired", "Expired"),
    ],
        compute="_compute_membership_status",
        string="Membership Status",
    )

    current_year_paid = fields.Boolean(
        compute="_compute_current_year_paid",
        string="Paid This Year",
    )

    @api.depends("payment_ids.payment_year")
    def _compute_current_year_paid(self):
        current_year = fields.Date.today().year

        for member in self:
            member.current_year_paid = any(
                payment.payment_year == current_year
                for payment in member.payment_ids
            )

    @api.depends(
        "payment_ids.payment_year",
        "membership_period_ids.start_date",
        "membership_period_ids.end_date",
    )
    def _compute_membership_status(self):
        today = fields.Date.today()
        current_year = today.year

        for member in self:
            has_current_period = any(
                period.start_date <= today
                and (
                    not period.end_date
                    or period.end_date >= today
                )
                for period in member.membership_period_ids
            )

            has_valid_payment = any(
                payment.payment_year + 1 >= current_year
                for payment in member.payment_ids
            )

            if has_current_period and has_valid_payment:
                member.membership_status = "active"

            elif member.payment_ids and not has_valid_payment:
                member.membership_status = "expired"

            else:
                member.membership_status = "pending"

    # Academic information

    university_id = fields.Many2one(
        "res.partner",
        domain=[("is_company", "=", True)],
        string="University",
    )

    study_field = fields.Char()

    education_level = fields.Selection([
        ("bachelor", "Bachelor"),
        ("master", "Master"),
        ("phd", "PhD"),
        ("other", "Other"),
    ])

    # Professional information

    employer_id = fields.Many2one(
        "res.partner",
        domain=[("is_company", "=", True)],
        string="Employer",
    )

    job_title = fields.Char()

    # Skills and interests

    skill_ids = fields.Many2many(
        "societas.skill",
        string="Skills",
    )

    interest_ids = fields.Many2many(
        "societas.interest",
        string="Interests",
    )

    # Availability

    available_hours_per_month = fields.Integer()

    availability_weekends = fields.Boolean()

    availability_evenings = fields.Boolean()

    can_travel = fields.Boolean()

    # Leadership

    board_position_ids = fields.One2many(
        "societas.board.position",
        "member_id",
    )

    # Departments

    department_ids = fields.Many2many(
        "societas.department",
        string="Departments",
    )

    # Additional information

    notes = fields.Html()

    _sql_constraints = [
        (
            "unique_partner_member",
            "UNIQUE(partner_id)",
            "A contact can only have one member profile.",
        ),
    ]
