"""
Módulo para tradução de textos usando MyMemory API
"""
import aiohttp
import asyncio
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class Translator:
    """Classe para tradução de textos usando MyMemory API"""
    
    TRANSLATE_API = "https://api.mymemory.translated.net/get"

    @staticmethod
    async def translate_text(text: str, target_language: str = 'pt-BR') -> Optional[str]:
        """
        Traduz texto usando MyMemory API (gratuita e confiável)
        
        Args:
            text: Texto a ser traduzido
            target_language: Idioma alvo (pt-BR padrão)
            
        Returns:
            Texto traduzido ou None se falhar
        """
        if not text or len(text) < 5:
            return text

        # MyMemory usa código de idioma simples: pt, es, en, etc
        target_lang_code = target_language.split('-')[0].lower()
        
        params = {
            "q": text[:500],  # Limitar a 500 caracteres
            "langpair": f"en|{target_lang_code}"  # Usar en explicitamente (feeds em inglês)
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    Translator.TRANSLATE_API,
                    params=params,
                    timeout=aiohttp.ClientTimeout(total=8),
                    ssl=False
                ) as response:
                    if response.status == 200:
                        try:
                            data = await response.json()
                            if data.get('responseStatus') == 200:
                                translated = data.get('responseData', {}).get('translatedText', '')
                                if translated:
                                    logger.info(f"✅ Tradução bem-sucedida para {target_language}")
                                    return translated
                                else:
                                    logger.debug(f"Resposta vazia da API")
                                    return text
                        except Exception as e:
                            logger.debug(f"Erro ao parsear JSON: {e}")
                            return text
                    else:
                        logger.debug(f"Status {response.status} da API")
                        return text
        except asyncio.TimeoutError:
            logger.debug(f"Timeout na tradução")
            return text
        except Exception as e:
            logger.debug(f"Erro ao traduzir: {type(e).__name__}: {e}")
            return text
        
        return text

    @staticmethod
    async def translate_title_and_summary(title: str, summary: str, target_language: str = 'pt-BR') -> tuple:
        """
        Traduz título e resumo
        
        Args:
            title: Título da notícia
            summary: Resumo/descrição da notícia
            target_language: Idioma alvo
            
        Returns:
            Tupla (título_traduzido, resumo_traduzido)
        """
        translated_title = await Translator.translate_text(title, target_language)
        translated_summary = await Translator.translate_text(summary, target_language)
        
        return translated_title or title, translated_summary or summary
