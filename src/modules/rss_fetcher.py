"""
Módulo para parsing e gerenciamento de RSS feeds
"""
import feedparser
import aiohttp
import asyncio
from typing import List, Dict, Optional
from datetime import datetime
from html.parser import HTMLParser
import logging
import re

logger = logging.getLogger(__name__)


class HTMLStripper(HTMLParser):
    """Remove tags HTML de um texto"""
    def __init__(self):
        super().__init__()
        self.reset()
        self.fed = []

    def handle_data(self, d):
        self.fed.append(d)

    def get_data(self):
        return ''.join(self.fed)


def strip_html_tags(html: str) -> str:
    """Remove tags HTML de um texto"""
    if not html:
        return ""
    s = HTMLStripper()
    try:
        s.feed(html)
        return s.get_data()
    except:
        return html


def extract_image_from_html(html: str) -> Optional[str]:
    """Extrai a primeira URL de imagem do HTML"""
    if not html:
        return None
    
    # Procurar por tag img
    img_match = re.search(r'<img[^>]+src=["\']([^"\']+)["\']', html, re.IGNORECASE)
    if img_match:
        url = img_match.group(1)
        # Validar se é uma URL válida
        if url.startswith('http'):
            return url
    
    return None


class RSSFetcher:
    """Classe para fazer fetch e parse de RSS feeds"""

    def __init__(self):
        self.feeds_data = {}

    async def fetch_feed(self, feed_url: str, feed_name: str) -> List[Dict]:
        """
        Faz fetch de um RSS feed
        
        Args:
            feed_url: URL do feed RSS
            feed_name: Nome do feed (para logging)
            
        Returns:
            Lista de dicionários com as notícias
        """
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(feed_url, timeout=aiohttp.ClientTimeout(total=15)) as response:
                    if response.status == 200:
                        content = await response.text()
                        feed = feedparser.parse(content)
                        
                        articles = []
                        for entry in feed.entries[:20]:  # Pega até 20 itens mais recentes
                            # Extrair imagem disponível
                            image_url = None
                            
                            # Tentar obter imagem de várias possíveis localizações
                            if hasattr(entry, 'image') and entry.image:
                                image_url = entry.image.get('href')
                            elif hasattr(entry, 'media_content') and entry.media_content:
                                image_url = entry.media_content[0].get('url')
                            elif 'media:content' in entry:
                                image_url = entry['media:content'][0]['url']
                            elif 'media:thumbnail' in entry:
                                image_url = entry['media:thumbnail'][0]['url']
                            elif hasattr(entry, 'links'):
                                for link in entry.links:
                                    if link.get('rel') == 'enclosure' and 'image' in link.get('type', ''):
                                        image_url = link.get('href')
                                        break
                            
                            # Se não encontrou imagem de capa, procurar no conteúdo/summary
                            if not image_url:
                                summary_html = entry.get('summary', entry.get('description', ''))
                                if summary_html:
                                    image_url = extract_image_from_html(summary_html)
                            
                            # Se ainda não tem, procurar no conteúdo
                            if not image_url and hasattr(entry, 'content'):
                                for content in entry.content:
                                    img = extract_image_from_html(content.get('value', ''))
                                    if img:
                                        image_url = img
                                        break
                            
                            article = {
                                'id': entry.get('id', entry.get('link', '')),
                                'title': entry.get('title', 'Sem título'),
                                'link': entry.get('link', ''),
                                'published': entry.get('published', ''),
                                'summary': entry.get('summary', entry.get('description', '')),
                                'author': entry.get('author', 'Desconhecido'),
                                'source': feed_name,
                                'feed_url': feed_url,
                                'image_url': image_url  # Adicionar URL da imagem
                            }
                            
                            # Limpar HTML do resumo
                            article['summary'] = strip_html_tags(article['summary'])
                            
                            articles.append(article)
                        
                        logger.info(f"Feed '{feed_name}' carregado com {len(articles)} itens")
                        return articles
                    else:
                        logger.error(f"Erro ao carregar feed '{feed_name}': Status {response.status}")
                        return []
        except asyncio.TimeoutError:
            logger.error(f"Timeout ao carregar feed '{feed_name}'")
            return []
        except Exception as e:
            logger.error(f"Erro ao fazer fetch do feed '{feed_name}': {e}")
            return []

    async def fetch_all_feeds(self, feeds_config: Dict) -> Dict[str, List[Dict]]:
        """
        Faz fetch de todos os feeds simultaneamente
        
        Args:
            feeds_config: Dicionário com configuração dos feeds
            
        Returns:
            Dicionário com articles por feed
        """
        tasks = []
        feed_names = []
        
        for feed_key, feed_info in feeds_config.items():
            tasks.append(self.fetch_feed(feed_info['url'], feed_info['name']))
            feed_names.append(feed_key)
        
        results = await asyncio.gather(*tasks)
        
        all_articles = {}
        for feed_name, articles in zip(feed_names, results):
            all_articles[feed_name] = articles
        
        return all_articles

    def get_feed_by_name(self, feed_name: str) -> Optional[str]:
        """Obtém a URL de um feed pelo nome"""
        return self.feeds_data.get(feed_name)
