import requests
from odoo import models, fields, api

class AutoRespons(models.Model):
    _name = 'chatbot.auto.respons'
    _description = 'Auto Respons'

    question = fields.Text(required=True)
    respons = fields.Text(required=True)