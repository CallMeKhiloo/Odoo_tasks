from odoo import fields , models, api
from odoo.exceptions import ValidationError

class ResPartnerTemplate(models.Model):
    _inherit = 'res.partner'

    related_patient_id = fields.Many2one(
        'hms.patient',
        string='Related Patient'
    )

    @api.constrains('related_patient_id')
    def _check_unique_email(self):
        for record in self:
            if record.related_patient_id and record.related_patient_id.email:

                existing = self.search([
                    ('id', '!=', record.id),
                    ('related_patient_id.email', '=', record.related_patient_id.email)
                ], limit=1)

                if existing:
                    raise ValidationError(
                        "This patient email is already linked to another customer."
                    )