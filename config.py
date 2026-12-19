#Supoort group @rexbotschat
#Supoort group @rexbotschat
#Supoort group @rexbotschat
# CantarellaBots
# Don't Remove Credit
# Telegram Channel @CantarellaBots
#Supoort group @rexbotschat


import os

class Config:
    BOT_TOKEN = os.getenv("BOT_TOKEN", "9274582274:AAG1-QqzK6x8rMZ3SQSmzTcqQpPOgbGXg7k")
    USER_ID = int(os.getenv("USER_ID", "6426143861"))
    API_ID = int(os.getenv("API_ID", "28864343"))
    API_HASH = os.getenv("API_HASH", "50f2a1b19f0fd9d50da2241c7c0cda40")
    DB_NAME = os.getenv("DB_NAME", "cluster0")
    DB_URL = os.getenv("DB_URL", "mongodb+srv://newsudo:786780@cluster0.pbiae8a.mongodb.net/?appName=Cluster0")
    CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "300"))
    MAX_CHAPTERS_PER_CHECK = int(os.getenv("MAX_CHAPTERS", "5"))
    DOWNLOAD_DIR = "downloads"
    STATE_FILE = "bot_state.json"
    CACHE_FILE = "manga_ids_cache.json"
    API_BASE = "https://api.mangadex.org"
    WEB_BASE = "https://mangadex.org"
    LOOKBACK_HOURS = 24
    MAX_IMAGE_SIZE = 10 * 1024 * 1024
    MAX_PDF_SIZE = 50 * 1024 * 1024
    USE_DATABASE = os.getenv("USE_DATABASE", "True").lower() == "True"
    
    PORT = int(os.getenv("PORT", "8080"))
    TG_BOT_WORKERS = int(os.getenv("TG_BOT_WORKERS", "4"))

    PICS = [
        "https://i.ibb.co/m762LdR/file-926.jpg","https://i.ibb.co/PGwRbpg3/file-927.jpg","https://i.ibb.co/7xWPwj6s/file-942.jpg","https://i.ibb.co/Fk4QCRcd/file-1660.jpg","https://i.ibb.co/5X0jTM9N/file-1661.jpg","https://i.ibb.co/9mSwLDCC/file-1683.jpg","https://i.ibb.co/HL3msJ74/file-1684.jpg"
    ]

    DEFAULT_FILENAME_FORMAT = "{manga_name} [Ch-{chapter}]"


# CantarellaBots
# Don't Remove Credit
# Telegram Channel @CantarellaBots
#Supoort group @rexbotschat
