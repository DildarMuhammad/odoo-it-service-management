from odoo import models, fields, api
from odoo.exceptions import UserError


class ITTicket(models.Model):
    _name = 'it.ticket'
    _description = 'IT Support Ticket'
    _order = 'create_date desc'

    reference = fields.Char(
        string='Ticket Reference',
        required=True,
        copy=False,
        readonly=True,
        default='New'
    )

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
        required=True,
        readonly=True
    )

    date = fields.Date(
        string='Request Date',
        default=fields.Date.today
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('reference', 'New') == 'New':
                vals['reference'] = (
                        self.env['ir.sequence'].next_by_code(
                            'it.ticket.sequence'
                        ) or 'New'
                )
        return super().create(vals_list)

    def action_start(self):
        self.ensure_one()

        if self.state != 'new':
            raise UserError(
                "Only new tickets can be started."
            )

        self.state = 'in_progress'

        return True

    def action_resolve(self):
        self.ensure_one()

        if self.state != 'in_progress':
            raise UserError(
                "Only in-progress tickets can be resolved."
            )

        self.state = 'resolved'

        return True

    def action_cancel(self):
        self.ensure_one()

        if self.state not in ('new', 'in_progress'):
            raise UserError(
                "Only new or in-progress tickets can be cancelled."
            )

        self.state = 'cancelled'

        return True
