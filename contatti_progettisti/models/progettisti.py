# 1. Importiamo gli strumenti necessari
from odoo import models, fields

# 2. Definiamo la classe che estende il contatto
class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_progettista = fields.Boolean(string='È un Progettista')
    
    # Campo Selection: una lista di tuple (codice_db, etichetta_visibile)
    specializzazione = fields.Selection([
        ('architetto', 'Architetto'),
        ('ingegnere', 'Ingegnere'),
        ('geometra', 'Geometra'),
        ('perito', 'Perito Industriale')
    ], string='Specializzazione')