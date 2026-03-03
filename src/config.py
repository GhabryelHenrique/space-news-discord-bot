import os
from dotenv import load_dotenv

load_dotenv()

# Discord Configuration
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN', 'seu_token_aqui')
CHANNEL_ID_NOTICIAS = int(os.getenv('CHANNEL_ID_NOTICIAS', '0'))
CHANNEL_ID_IOTD = int(os.getenv('CHANNEL_ID_IOTD', '0'))
CHANNEL_ID_LOGS = int(os.getenv('CHANNEL_ID_LOGS', '0'))

# Translation Configuration
ENABLE_TRANSLATION = bool(int(os.getenv('ENABLE_TRANSLATION', '1')))
TARGET_LANGUAGE = os.getenv('TARGET_LANGUAGE', 'pt-BR')

# Bot Configuration
BOT_PREFIX = os.getenv('BOT_PREFIX', '!')

# RSS Feeds Configuration
RSS_FEEDS = {
    'nasa_iotd': {
        'url': 'https://www.nasa.gov/feeds/iotd-feed/',
        'channel_id': 'CHANNEL_ID_IOTD',
        'frequency': 'daily',  # Uma vez por dia
        'name': 'NASA - Imagem do Dia'
    },
    'nasa_general': {
        'url': 'https://www.nasa.gov/feed/',
        'channel_id': 'CHANNEL_ID_NOTICIAS',
        'frequency': 'hourly',
        'name': 'NASA - Notícias Gerais'
    },
    'space_com': {
        'url': 'https://www.space.com/feeds.xml',
        'channel_id': 'CHANNEL_ID_NOTICIAS',
        'frequency': 'hourly',
        'name': 'Space.com'
    },
    'space_today': {
        'url': 'https://spacetoday.com.br/rss',
        'channel_id': 'CHANNEL_ID_NOTICIAS',
        'frequency': 'hourly',
        'name': 'Space Today Brasil'
    },
    'jpl_nasa': {
        'url': 'https://www.jpl.nasa.gov/feeds/news/',
        'channel_id': 'CHANNEL_ID_NOTICIAS',
        'frequency': 'hourly',
        'name': 'NASA JPL - Notícias'
    }
}

# Intervalo de verificação (em segundos)
CHECK_INTERVAL = 3600  # 1 hora

# Arquivo para rastrear notícias já enviadas
SENT_ITEMS_FILE = 'sent_items.json'
