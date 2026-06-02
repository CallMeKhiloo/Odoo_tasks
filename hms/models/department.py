from odoo import models, fields

class Department(models.Model):
    _name = 'hms.department'
    _description = 'Department'
    _rec_name = 'name'

    name = fields.Char(string='Name', required=True)

    description = fields.Text(string='Description')

    capacity = fields.Integer(string='Capacity')

    is_opened = fields.Boolean(string='Is Opened')

    patient_ids = fields.One2many('hms.patient', 'department_id', string='Patients')
