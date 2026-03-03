# Configuração Avançada do Bot de Notícias de Espaço

Este arquivo documenta as opções avançadas de configuração.

## Arquivo `config.py`

### Variáveis Personalizáveis

#### 1. **Intervalo de Verificação**
```python
# Em segundos
CHECK_INTERVAL = 3600  # 1 hora

# Exemplos:
CHECK_INTERVAL = 300    # 5 minutos (teste)
CHECK_INTERVAL = 1800   # 30 minutos
CHECK_INTERVAL = 7200   # 2 horas
CHECK_INTERVAL = 86400  # 24 horas
```

#### 2. **Configuração de RSS Feeds**

Adicionar novo feed:
```python
RSS_FEEDS = {
    'seu_novo_feed': {
        'url': 'https://exemplo.com/feed.xml',
        'channel_id': 'CHANNEL_ID_NOTICIAS',  # ou 'CHANNEL_ID_IOTD'
        'frequency': 'hourly',  # ou 'daily'
        'name': 'Nome do Feed para Exibição'
    }
}
```

Remover um feed (comentar):
```python
# 'space_com': {
#     'url': 'https://www.space.com/feeds.xml',
#     ...
# }
```

#### 3. **Número de Artigos por Feed**

Em `rss_fetcher.py`, procure por:
```python
for entry in feed.entries[:20]:  # Pega até 20 itens
```

Mudar para:
```python
for entry in feed.entries[:50]:  # Pega até 50 itens
```

---

## Arquivo `.env`

### Variáveis Avançadas (não documentadas por padrão)

Você pode adicionar no `.env`:

```env
# Logging
LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR, CRITICAL

# Timeout para requisições (segundos)
REQUEST_TIMEOUT=15

# Máximo de itens a rastrear
MAX_TRACKED_ITEMS=5000

# Delay entre envios (segundos)
MESSAGE_DELAY=2
```

---

## Customizações de Código

### 1. Alterar Limite de Caracteres de Tradução

Em `translator.py`:
```python
async def translate_text(text: str, target_language: str = 'pt-BR'):
    # Atual
    payload = {
        "q": text[:500],  # 500 caracteres
        ...
    }
```

Mudar para:
```python
    payload = {
        "q": text[:300],  # 300 caracteres (mais rápido)
        ...
    }
```

### 2. Personalizar Embeds do Discord

Em `main.py`, procure por `discord.Embed`:

```python
embed = discord.Embed(
    title=title,
    description=summary,
    url=article['link'],
    color=discord.Color.blue(),  # Mudar cor
    timestamp=datetime.now()
)

# Adicionar campos extras
embed.add_field(name="Autor", value=article['author'], inline=False)
embed.add_field(name="Data", value=article['published'], inline=False)
```

### 3. Ignorar Certas Fontes para Tradução

Em `main.py`, procure por:
```python
if config.ENABLE_TRANSLATION and article['source'] != 'Space Today Brasil':
```

Para adicionar mais fontes que não serão traduzidas:
```python
if config.ENABLE_TRANSLATION and article['source'] not in ['Space Today Brasil', 'NASA IOTD']:
```

### 4. Filtrar Artigos por Palavra-Chave

Em `main.py`, método `send_articles_to_discord()`:

```python
# Adicionar após obter o artigo
keywords = ['Marte', 'Lua', 'Saturno']  # Palavras-chave desejadas
if not any(keyword.lower() in article['title'].lower() for keyword in keywords):
    continue  # Pular este artigo
```

---

## Base de Dados Alternativa

### Usar SQLite em vez de JSON

Substitua `sent_tracker.py`:

```python
import sqlite3
from datetime import datetime

class SentItemsTracker:
    def __init__(self, db_file='sent_items.db'):
        self.conn = sqlite3.connect(db_file)
        self.create_table()
    
    def create_table(self):
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS sent_items (
                id TEXT PRIMARY KEY,
                title TEXT,
                source TEXT,
                sent_at TIMESTAMP
            )
        ''')
        self.conn.commit()
    
    def is_sent(self, item_id):
        cursor = self.conn.execute(
            'SELECT 1 FROM sent_items WHERE id = ?', 
            (item_id,)
        )
        return cursor.fetchone() is not None
    
    def mark_as_sent(self, item_id, title='', source=''):
        self.conn.execute(
            'INSERT INTO sent_items VALUES (?, ?, ?, ?)',
            (item_id, title, source, datetime.now())
        )
        self.conn.commit()
```

---

## Proxy (para redes corporativas)

Em `rss_fetcher.py`:

```python
async def fetch_feed(self, feed_url: str, feed_name: str):
    connector = aiohttp.TCPConnector(
        # Configurar proxy
        ssl=False
    )
    
    async with aiohttp.ClientSession(connector=connector) as session:
        async with session.get(
            feed_url,
            proxy='http://seu-proxy:porta',  # Adicionar proxy
            timeout=aiohttp.ClientTimeout(total=15)
        ) as response:
            ...
```

---

## Múltiplos Idiomas

Em `config.py`:

```python
TRANSLATION_TARGETS = {
    'pt-BR': 'portuguese',
    'es': 'spanish',
    'en': 'english'
}
```

Em `main.py`, altere para:

```python
for lang in config.TRANSLATION_TARGETS:
    if config.ENABLE_TRANSLATION:
        title, summary = await translator.translate_title_and_summary(
            title, summary, lang
        )
```

---

## Sincronização com Banco de Dados Externo

Para persistência em servidor:

```python
# Usar PostgreSQL, MySQL, etc.
import databases

DATABASE_URL = "postgresql://user:password@localhost/bot_noticias"
database = databases.Database(DATABASE_URL)

async def mark_as_sent(item_id):
    await database.execute(
        query="INSERT INTO sent_items (id) VALUES (:id)",
        values={"id": item_id}
    )
```

---

## Agendamento Customizado

Para horários específicos usando APScheduler:

```bash
pip install APScheduler
```

```python
from apscheduler.schedulers.asyncio import AsyncIOScheduler

scheduler = AsyncIOScheduler()

@bot.event
async def on_ready():
    # Dentro do on_ready():
    scheduler.add_job(check_feeds, 'cron', hour='*', minute='0')
    scheduler.start()
```

---

## Webhook para Notificações Externas

Após enviar para Discord, enviar também para outro serviço:

```python
async def send_articles_to_discord(articles_and_configs):
    # ... código existente ...
    
    # Enviar também para webhook
    await send_to_webhook(article, 'seu_webhook_url')

async def send_to_webhook(article, webhook_url):
    payload = {
        'title': article['title'],
        'url': article['link'],
        'source': article['source']
    }
    async with aiohttp.ClientSession() as session:
        await session.post(webhook_url, json=payload)
```

---

**Lembre-se:** Sempre fazer backup de suas configurações antes de grandes mudanças!
