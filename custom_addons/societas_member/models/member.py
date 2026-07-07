from odoo import models, fields

class SocietasMember(models.Model):
    _name = "societas.member"
    _description = "Member Profile"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    # Display name
    name = fields.Char(
        related="partner_id.name",
        store=True,
    )

    partner_id = fields.Many2one(
        "res.partner",
        required=True,
        ondelete="cascade",
    )

    active = fields.Boolean(default=True)

    # Membership
    membership_period_ids = fields.One2many(
        "societas.membership_period",
        "member_id",
    )

    # Academic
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

    # Professional
    employer_id = fields.Many2one(
        "res.partner",
        domain=[("is_company", "=", True)],
        string="Employer",
    )
    job_title = fields.Char()

    # Matching
    skill_ids = fields.Many2many("societas.skill")
    interest_ids = fields.Many2many("societas.interest")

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

    # Team
    department_ids = fields.Many2many(
        "societas.department",
        string="Departments",
    )
    # Meta
    notes = fields.Html()