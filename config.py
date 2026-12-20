# CantarellaBots
# Don't Remove Credit
# Telegram Channel @CantarellaBots
#Supoort group @rexbotschat

import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:  # python-dotenv is optional at runtime
    pass


def _require(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(
            f"Missing required setting {name}. Set it as an environment variable "
            f"(or in a .env file, see .env.example)."
        )
    return value


def _bool(name: str, default: str = "true") -> bool:
    return os.getenv(name, default).strip().lower() in ("1", "true", "yes", "on")


class Config:
    # ---- Secrets: NEVER hardcode these. Use env vars / .env ----
    BOT_TOKEN = _require("9274582274:AAG1-QqzK6x8rMZ3SQSmzTcqQpPOgbGXg7k")
    API_ID = int(_require("28864343"))
    API_HASH = _require("50f2a1b19f0fd9d50da2241c7c0cda40")
    USER_ID = int(_require("6426143861"))
    DB_URL = _require("mongodb+srv://newsudo:786780@cluster0.pbiae8a.mongodb.net/?appName=Cluster0")

    # Atlas treats DB names case-insensitively: "Cluster0" and "cluster0" CONFLICT.
    # Use the exact name that already exists in your cluster (the bot also auto-corrects the case).
    DB_NAME = os.getenv("DB_NAME", "Cluster0")

    # ---- Monitoring ----
    CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "300"))
    MAX_CHAPTERS_PER_CHECK = int(os.getenv("MAX_CHAPTERS", "5"))
    LOOKBACK_HOURS = int(os.getenv("LOOKBACK_HOURS", "24"))
    CHAPTER_ORDER = os.getenv("CHAPTER_ORDER", "desc")  # desc = newest first
    MONITOR_ON_START = os.getenv("MONITOR_ON_START", "paused")  # paused | keep | on

    # ---- Paths ----
    DOWNLOAD_DIR = "downloads"
    STATE_FILE = "bot_state.json"
    CACHE_FILE = "manga_ids_cache.json"

    # ---- MangaDex ----
    API_BASE = "https://api.mangadex.org"
    WEB_BASE = "https://mangadex.org"
    # MangaDex blocks fake-browser User-Agents. Use a descriptive one.
    USER_AGENT = os.getenv(
        "USER_AGENT",
        "AutoMangaBot/2.0 (+https://github.com/ZENCURSE/AUTO-MANGA-BOT)",
    )

    # ---- Limits ----
    MAX_IMAGE_SIZE = 10 * 1024 * 1024
    MAX_PDF_SIZE = 50 * 1024 * 1024

    # ---- Low-resource tuning (good defaults for free servers, 256-512 MB RAM) ----
    USE_DATABASE = _bool("USE_DATABASE", "true")
    DL_CONCURRENCY = int(os.getenv("DL_CONCURRENCY", "4"))      # parallel image downloads
    PDF_MAX_DIM = int(os.getenv("PDF_MAX_DIM", "1600"))          # px, longest side
    PDF_JPEG_QUALITY = int(os.getenv("PDF_JPEG_QUALITY", "80"))
    TG_BOT_WORKERS = int(os.getenv("TG_BOT_WORKERS", "2"))
    DB_CACHE_TTL = int(os.getenv("DB_CACHE_TTL", "30"))          # seconds
    MAX_CACHE_ENTRIES = int(os.getenv("MAX_CACHE_ENTRIES", "500"))

    # ---- Web server / keep-alive ----
    PORT = int(os.getenv("PORT", "8080"))
    # Render sets RENDER_EXTERNAL_URL automatically; set KEEP_ALIVE_URL on other hosts.
    KEEP_ALIVE_URL = os.getenv("KEEP_ALIVE_URL") or os.getenv("RENDER_EXTERNAL_URL") or ""
    KEEP_ALIVE_INTERVAL = int(os.getenv("KEEP_ALIVE_INTERVAL", "600"))

    PICS = [
        "https://i.ibb.co/m762LdR/file-926.jpg","https://i.ibb.co/PGwRbpg3/file-927.jpg","https://i.ibb.co/7xWPwj6s/file-942.jpg","https://i.ibb.co/Fk4QCRcd/file-1660.jpg","https://i.ibb.co/5X0jTM9N/file-1661.jpg","https://i.ibb.co/9mSwLDCC/file-1683.jpg","https://i.ibb.co/HL3msJ74/file-1684.jpg"
    ]

    DEFAULT_FILENAME_FORMAT = "{manga_name} [Ch-{chapter}]"


# CantarellaBots
# Don't Remove Credit
# Telegram Channel @CantarellaBots
#Supoort group @rexbotschat
