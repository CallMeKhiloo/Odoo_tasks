from odoo import models, fields

class Patient(models.Model):
    _name = 'hms.patient'
    _description = 'Patient'

    first_name = fields.Char(string='First Name', required=True)
    last_name = fields.Char(string='Last Name')

    blood_type = fields.Selection([
        ('a+', 'A+'),
        ('a-', 'A-'),
        ('b+', 'B+'),
        ('b-', 'B-'),
        ('ab+', 'AB+'),
        ('ab-', 'AB-'),
        ('o+', 'O+'),
        ('o-', 'O-'),
    ], string='Blood Type')

    pcr = fields.Boolean(string='PCR')

    birth_date = fields.Date(string='Birth Date')

    image = fields.Image(string='Image')

    history = fields.Html(string='History')

    address = fields.Text(string='Address')

    cr_ratio = fields.Float(string='CR Ratio')

    age = fields.Integer(string='Age')