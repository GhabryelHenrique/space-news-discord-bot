"""
Módulo para rastrear notícias já enviadas e evitar duplicatas
"""
import json
import os
from typing import Set, List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class SentItemsTracker:
    """Rastreia notícias já enviadas para evitar duplicatas"""

    def __init__(self, file_path: str = 'sent_items.json'):
        self.file_path = file_path
        self.sent_items: Set[str] = set()
        self.sent_history: List[dict] = []
        self.load()

    def load(self):
        """Carrega o arquivo de itens já enviados"""
        try:
            if os.path.exists(self.file_path):
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.sent_items = set(data.get('sent_items', []))
                    self.sent_history = data.get('history', [])[-1000:]  # Manter últimas 1000
                    logger.info(f"Carregados {len(self.sent_items)} itens enviados")
            else:
                logger.info("Arquivo de itens enviados não encontrado, criando novo")
        except Exception as e:
            logger.error(f"Erro ao carregar arquivo de itens: {e}")
            self.sent_items = set()
            self.sent_history = []

    def save(self):
        """Salva o arquivo de itens enviados"""
        try:
            data = {
                'sent_items': list(self.sent_items),
                'history': self.sent_history
            }
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            logger.error(f"Erro ao salvar arquivo de itens: {e}")

    def is_sent(self, item_id: str) -> bool:
        """
        Verifica se um item já foi enviado
        
        Args:
            item_id: ID único da notícia
            
        Returns:
            True se já foi enviado, False caso contrário
        """
        return item_id in self.sent_items

    def mark_as_sent(self, item_id: str, title: str = '', source: str = ''):
        """
        Marca um item como enviado
        
        Args:
            item_id: ID único da notícia
            title: Título da notícia (para histórico)
            source: Fonte da notícia
        """
        if item_id not in self.sent_items:
            self.sent_items.add(item_id)
            self.sent_history.append({
                'id': item_id,
                'title': title,
                'source': source,
                'sent_at': datetime.now().isoformat()
            })
            self.save()
            logger.info(f"Item marcado como enviado: {item_id}")

    def clear_old_items(self, max_items: int = 5000):
        """
        Remove itens antigos se ultrapassar o limite
        
        Args:
            max_items: Número máximo de itens a rastrear
        """
        if len(self.sent_items) > max_items:
            # Manter apenas os últimos max_items do histórico
            recent_history = self.sent_history[-max_items:]
            self.sent_items = set(item['id'] for item in recent_history)
            self.sent_history = recent_history
            self.save()
            logger.info(f"Limpeza de itens antigos: {len(self.sent_items)} itens mantidos")
