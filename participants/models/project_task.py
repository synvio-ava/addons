from odoo import models, fields, api


class ProjectTask(models.Model):
    _inherit = "project.task"

    participant_ids = fields.One2many(
        "project.task.participant", "task_id", string="Participants"
    )
