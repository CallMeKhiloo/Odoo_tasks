from odoo import models, fields, api
from odoo.exceptions import ValidationError
import re

class Patient(models.Model):
    _name = 'hms.patient'
    _description = 'Patient'
    _rec_name = 'first_name'

    first_name = fields.Char(string='First Name', required=True)
    last_name = fields.Char(string='Last Name', required=True)

    email = fields.Char(string='Email', required=True)

    _sql_constraints = [
        ('email_unique', 'UNIQUE(email)', 'The email must be unique.'),
    ]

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

    age = fields.Integer(string = 'Age' , compute = '_compute_age' , store = True)

    state = fields.Selection([
        ('undetermined', 'Undetermined'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('serious', 'Serious'),
    ], string='State')

    department_id = fields.Many2one('hms.department', string='Department')

    doctors_ids = fields.Many2many('hms.doctor', string='Doctors')

    department_capacity = fields.Integer(string='Department Capacity', related='department_id.capacity')

    def update_state(self):
        if self.state == 'undetermined':
            self.state = 'good'
        elif self.state == 'good':
            self.state = 'fair'
        elif self.state == 'fair':
            self.state = 'serious'
        elif self.state == 'serious':
            self.state = 'undetermined'
        else:
            self.state = 'undetermined'

    @api.onchange('age')
    def track_age(self):
        if self.age != 0 and self.age < 30:
            self.pcr = True
            return {
                'warning' : {
                    'title' : 'age Change Warning',
                    'message' : 'PCR is Changed to %s'%(self.pcr)
                }
            }
        
    @api.depends('birth_date')
    def _compute_age(self):
        for record in self:
            if record.birth_date:
                today = fields.Date.today()
                age = today.year - record.birth_date.year - ((today.month, today.day) < (record.birth_date.month, record.birth_date.day))
                record.age = age
            else:
                record.age = 0

    @api.constrains('email')
    def _check_email(self):
        for record in self:
            if record.email and not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', record.email):
                raise ValidationError('Invalid email format.')