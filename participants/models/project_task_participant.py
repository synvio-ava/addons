from odoo import models, fields, api
from datetime import timedelta


class ProjectTaskParticipants(models.Model):
    _name = "project.task.participant"
    _description = "Project Task Participant"

    task_id = fields.Many2one("project.task", string="Task", required=True)

    contact_id = fields.Many2one("res.partner", string="Partcipant", required=True)
    start = fields.Datetime(string="Start tijd", required=True)
    duration = fields.Float(string="Duur", required=True)
    end = fields.Datetime(compute="_compute_date_end", string="Einde")
    is_presence = fields.Boolean(string="Aanwezig")

    @api.depends("start", "duration")
    def _compute_date_end(self):
        for record in self:
            if record.start and record.duration:
                record.end = record.start + timedelta(hours=record.duration)
            else:
                record.end = False
