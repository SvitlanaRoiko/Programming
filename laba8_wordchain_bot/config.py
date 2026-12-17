import os
from dotenv import load_dotenv

load_dotenv()  # читає файл .env і ховає його вміст від чужих очей

BOT_TOKEN = os.getenv("BOT_TOKEN")  # токен НЕ пишемо в коді — тільки з .env
