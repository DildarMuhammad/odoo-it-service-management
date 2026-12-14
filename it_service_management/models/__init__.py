from odoo import models, fields


class ITTicket(models.Model):
    _name = 'it.ticket'
    _description = 'IT Support Ticket'
    _order = 'create_date desc'

    name = fields.Char(
        string='Subject',
        required=True
    )

    description = fields.Text(
        string='Description'
    )

    requester_id = fields.Many2one(
        'res.users',
        string='Requester',
        default=lambda self: self.env.user,
        required=True
    )

    assigned_to_id = fields.Many2one(
        'res.users',
        string='Assigned To'
    )

    priority = fields.Selection(
        [
            ('0', 'Low'),
            ('1', 'Normal'),
            ('2', 'High'),
            ('3', 'Urgent'),
        ],
        string='Priority',
        default='1'
    )

    state = fields.Selection(
        [
            ('new', 'New'),
            ('in_progress', 'In Progress'),
            ('resolved', 'Resolved'),
            ('cancelled', 'Cancelled'),
        ],
        string='Status',
        default='new',
        required=True
    )

    date = fields.Date(
        string='Request Date',
        default=fields.Date.today
    )