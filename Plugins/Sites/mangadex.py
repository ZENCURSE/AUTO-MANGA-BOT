# CantarellaBots
# Don't Remove Credit
# Telegram Channel @CantarellaBots
#Supoort group @rexbotschat

import aiohttp
import asyncio
import logging
import time
from datetime import datetime, timedelta
from typing import List, Dict, Optional

logger = logging.getLogger(__name__)

class MangaDexBlocked(Exception):
    """MangaDex answered with an HTML bot-challenge instead of JSON."""


class MangaDexAPI:
    # Shared between instances (a new instance is created every check cycle),
    # so a block/backoff is remembered instead of hammering the API again.
    _blocked_until = 0.0
    _block_count = 0

    def __init__(self, Config):
        self.Config = Config
        self.rate_limit_delay = 0.5
        self.session = None

    def _headers(self):
        return {
            'User-Agent': getattr(self.Config, 'USER_AGENT', 'AutoMangaBot/2.0'),
            'Accept': 'application/json',
        }

    def _new_session(self):
        return aiohttp.ClientSession(
            headers=self._headers(),
            timeout=aiohttp.ClientTimeout(total=45, connect=20),
            connector=aiohttp.TCPConnector(limit=4),
        )

    async def __aenter__(self):
        self.session = self._new_session()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
            await asyncio.sleep(0.1)
            self.session = None

    @classmethod
    def _register_block(cls):
        cls._block_count += 1
        # 5 min, 10, 20 ... capped at 30 min
        wait = min(300 * (2 ** (cls._block_count - 1)), 1800)
        cls._blocked_until = time.time() + wait
        return wait

    async def api_request(self, endpoint: str, params: dict = None, retries: int = 3) -> Optional[dict]:
        remaining = MangaDexAPI._blocked_until - time.time()
        if remaining > 0:
            logger.warning(f"MangaDex cooldown active, skipping request ({int(remaining)}s left)")
            return None

        own_session = False
        if not self.session:
            self.session = self._new_session()
            own_session = True

        try:
            for attempt in range(retries):
                try:
                    await asyncio.sleep(self.rate_limit_delay)
                    url = f"{self.Config.API_BASE}{endpoint}"
                    async with self.session.get(url, params=params, allow_redirects=False) as response:
                        if response.status == 429:
                            wait = min(int(response.headers.get('Retry-After', 5)), 60)
                            logger.warning(f"Rate limited, waiting {wait}s")
                            await asyncio.sleep(wait)
                            continue

                        ctype = response.headers.get('Content-Type', '')
                        # Bot challenge: redirect to /edge/challenge or an HTML page
                        if 300 <= response.status < 400 or 'json' not in ctype.lower():
                            wait = self._register_block()
                            logger.error(
                                f"MangaDex blocked the request (status {response.status}, {ctype or 'no content-type'}). "
                                f"Backing off {wait // 60} min. Check USER_AGENT / try another IP."
                            )
                            return None

                        if response.status >= 500:
                            raise aiohttp.ClientResponseError(
                                response.request_info, response.history, status=response.status)
                        response.raise_for_status()
                        MangaDexAPI._block_count = 0
                        return await response.json()
                except Exception as e:
                    logger.error(f"API request failed (attempt {attempt + 1}): {e}")
                    if attempt < retries - 1:
                        await asyncio.sleep(2 ** (attempt + 1))
            return None
        finally:
            if own_session and self.session:
                await self.session.close()
                self.session = None

    async def get_manga_info(self, manga_id: str) -> Optional[Dict]:
        try:
            params = {'includes[]': ['cover_art']}
            data = await self.api_request(f'/manga/{manga_id}', params)
            if not data or data.get('result') != 'ok':
                return None
            manga = data['data']
            attrs = manga['attributes']
            title_obj = attrs.get('title', {})
            title = title_obj.get('en', next(iter(title_obj.values())) if title_obj else 'Unknown')
            cover_url = None
            for rel in manga.get('relationships', []):
                if rel['type'] == 'cover_art':
                    cover_file = rel.get('attributes', {}).get('fileName')
                    if cover_file:
                        cover_url = f"https://uploads.mangadex.org/covers/{manga_id}/{cover_file}.256.jpg"
                    break
            return {'id': manga_id, 'title': title, 'cover_url': cover_url}
        except Exception as e:
            logger.error(f"Failed to get manga info: {e}")
            return None

    async def get_latest_chapters(self, offset: int = 0) -> List[Dict]:
        """
        Fetches latest chapters from the last 24 hours (or configured lookback).
        """
        try:
            lookback = getattr(self.Config, 'LOOKBACK_HOURS', 24)
            time_threshold = datetime.utcnow() - timedelta(hours=lookback)
            time_str = time_threshold.strftime('%Y-%m-%dT%H:%M:%S')

            params = {
                "translatedLanguage[]": ["en"],
                "order[publishAt]": getattr(self.Config, "CHAPTER_ORDER", "desc"),
                "limit": 50,
                "offset": offset,
                "includes[]": ["manga", "scanlation_group"],
                "contentRating[]": ["safe", "suggestive"],
                "publishAtSince": time_str
            }

            data = await self.api_request('/chapter', params)
            if not data or not data.get('data'):
                return []

            chapters = []
            for item in data['data']:
                attrs = item['attributes']
                if attrs.get('externalUrl'):
                    continue

                manga_id = None
                manga_title = "Unknown"
                for rel in item.get('relationships', []):
                    if rel['type'] == 'manga':
                        manga_id = rel['id']
                        title_obj = rel.get('attributes', {}).get('title', {})
                        manga_title = title_obj.get('en', next(iter(title_obj.values())) if title_obj else 'Unknown')
                        break
                if not manga_id:
                    continue

                group_name = "Unknown"
                for rel in item.get('relationships', []):
                    if rel['type'] == 'scanlation_group':
                        group_name = rel.get('attributes', {}).get('name', 'Unknown')
                        break

                chapters.append({
                    'id': item['id'],
                    'manga_id': manga_id,
                    'manga_title': manga_title,
                    'number': attrs.get('chapter', '0'),
                    'title': attrs.get('title', ''),
                    'group': group_name,
                    'publishAt': attrs.get('publishAt', '')
                })

            return chapters
        except Exception as e:
            logger.error(f"Failed to get chapters: {e}")
            return []

    async def get_chapter_images(self, chapter_id: str) -> Optional[List[str]]:
        try:
            data = await self.api_request(f'/at-home/server/{chapter_id}')
            if not data or data.get('result') != 'ok':
                return None
            base_url = data['baseUrl']
            chapter_hash = data['chapter']['hash']
            filenames = data['chapter']['data']
            return [f"{base_url}/data/{chapter_hash}/{fname}" for fname in filenames]
        except Exception as e:
            logger.error(f"Failed to get images: {e}")
            return None


# CantarellaBots
# Don't Remove Credit
# Telegram Channel @CantarellaBots
#Supoort group @rexbotschat