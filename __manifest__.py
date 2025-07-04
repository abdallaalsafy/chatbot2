{
    "name": "Chatbot (Groq2)",
      'summary': """
                 Linking an AI chat tool to Odoo
               """,
    'description': """
	Linking an AI chat tool to Odoo
    """,
    'author': "abdallaalsafy",
    'website': "https://www.facebook.com/abdalla6alsafy",
    "version": "18.0",
    "depends": ["base", "web"],
    "data": [
        "security/ir.model.access.csv",
        "views/chat_views.xml",
        "views/menu.xml",
        "data/chatbot.auto.respons.csv",
    ],
    "assets": {
        "web.assets_backend": [
            "chatbot2/static/src/main.js",
            "chatbot2/static/src/components/chat_window.js",
            "chatbot2/static/src/components/chat_window.xml"
        ],
    },
    "installable": True,
    "application": True,
}