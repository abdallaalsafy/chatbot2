import requests
from odoo import models, fields, api

class ChatMessage(models.Model):
    _name = 'chatbot.message'
    _description = 'Chatbot Message'
    _order = 'create_date ASC'

    author = fields.Selection([('user', 'User'), ('bot', 'Groq')], required=True)
    body = fields.Text(required=True)
    create_date = fields.Datetime(readonly=True)

    @api.model
    def create_user_message(self, message):
        msg = self.create({
            'author': 'user',
            'body': message
        })
        bot_response = self.env['chatbot.message'].get_groq_reply(message)
        self.create({
            'author': 'bot',
            'body': bot_response
        })
        return True

    def get_groq_reply(self, prompt):
        try:
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={
                    #"Authorization": "Bearer Call me To get You The Key",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "meta-llama/llama-4-scout-17b-16e-instruct",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.7
                },
                timeout=10,
            )

            data = response.json()

            return data["choices"][0]["message"]["content"]
        except Exception as e:
            return "❌ حدث خطأ في الاتصال بالبوت."