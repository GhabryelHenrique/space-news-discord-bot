"""
Teste dos componentes do bot sem precisar conectar ao Discord
Útil para validar feeds e tradução
"""

import sys
import asyncio
from pathlib import Path

# Adicionar o diretório src ao path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from modules import RSSFetcher, Translator, SentItemsTracker
from config import RSS_FEEDS, ENABLE_TRANSLATION, TARGET_LANGUAGE
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def test_rss_feeds():
    """Testa se os feeds RSS estão acessíveis"""
    print("\n" + "="*60)
    print("🔍 TESTE 1: Verificando RSS Feeds")
    print("="*60)
    
    fetcher = RSSFetcher()
    all_articles = await fetcher.fetch_all_feeds(RSS_FEEDS)
    
    for feed_key, articles in all_articles.items():
        feed_name = RSS_FEEDS[feed_key]['name']
        print(f"\n✓ {feed_name}: {len(articles)} artigos encontrados")
        
        if articles:
            print(f"  Primeiro artigo: {articles[0]['title'][:70]}...")
            print(f"  Link: {articles[0]['link']}")
    
    return all_articles


async def test_translation(articles):
    """Testa a funcionalidade de tradução"""
    print("\n" + "="*60)
    print("🌐 TESTE 2: Verificando Tradução")
    print("="*60)
    
    translator = Translator()
    
    # Pegar um artigo em inglês
    english_article = None
    for feed_key, feed_articles in articles.items():
        if feed_key != 'space_today' and feed_articles:
            english_article = feed_articles[0]
            break
    
    if english_article:
        title = english_article['title']
        print(f"\n📝 Texto original: {title[:70]}...")
        
        translated = await translator.translate_text(title, 'pt-BR')
        print(f"🇧🇷 Traduzido: {translated[:70]}...")
        
        if translated and translated != title:
            print("✓ Tradução funcionando!")
        else:
            print("⚠ Tradução pode estar desabilitada")
    else:
        print("⚠ Nenhum artigo em inglês encontrado para teste")


def test_sent_tracker():
    """Testa o rastreador de notícias enviadas"""
    print("\n" + "="*60)
    print("📊 TESTE 3: Verificando Rastreador de Notícias")
    print("="*60)
    
    tracker = SentItemsTracker()
    
    # Teste de adição
    test_id = "test-news-12345"
    test_title = "Test Article"
    test_source = "Test Source"
    
    print(f"\n📍 Marcando '{test_id}' como enviado...")
    tracker.mark_as_sent(test_id, test_title, test_source)
    
    # Teste de verificação
    if tracker.is_sent(test_id):
        print("✓ Artigo marcado com sucesso!")
    else:
        print("❌ Erro ao marcar artigo")
    
    # Info do tracker
    print(f"\n📈 Informações do Tracker:")
    print(f"  Total de itens rastreados: {len(tracker.sent_items)}")
    print(f"  Total de histórico: {len(tracker.sent_history)}")
    
    if tracker.sent_history:
        last = tracker.sent_history[-1]
        print(f"  Último item: {last['title']} ({last['send_at']})")


async def test_config():
    """Valida as configurações"""
    print("\n" + "="*60)
    print("⚙️ TESTE 4: Verificando Configurações")
    print("="*60)
    
    from config import (
        RSS_FEEDS, CHECK_INTERVAL, ENABLE_TRANSLATION, TARGET_LANGUAGE,
        BOT_PREFIX, CHANNEL_ID_NOTICIAS, CHANNEL_ID_IOTD, DISCORD_TOKEN
    )
    
    print(f"\n✓ Feeds configurados: {len(RSS_FEEDS)}")
    print(f"✓ Intervalo de verificação: {CHECK_INTERVAL} segundos")
    print(f"✓ Tradução ativa: {ENABLE_TRANSLATION}")
    print(f"✓ Idioma alvo: {TARGET_LANGUAGE}")
    print(f"✓ Prefixo do bot: {BOT_PREFIX}")
    
    # Validar IDs dos canais
    if CHANNEL_ID_NOTICIAS and CHANNEL_ID_NOTICIAS > 0:
        print(f"✓ ID do canal de notícias: {CHANNEL_ID_NOTICIAS}")
    else:
        print(f"⚠ ID do canal de notícias não configurado!")
    
    if CHANNEL_ID_IOTD and CHANNEL_ID_IOTD > 0:
        print(f"✓ ID do canal IOTD: {CHANNEL_ID_IOTD}")
    else:
        print(f"⚠ ID do canal IOTD não configurado!")
    
    # Token do bot
    if DISCORD_TOKEN and len(DISCORD_TOKEN) > 20:
        print(f"✓ Token do Discord configurado (primeiros 10 chars: {DISCORD_TOKEN[:10]}...)")
    else:
        print("❌ Token do Discord NÃO está configurado!")
        print("   Configure 'DISCORD_TOKEN' no arquivo .env")


async def run_all_tests():
    """Executa todos os testes"""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*15 + "TESTES DO BOT DE NOTÍCIAS" + " "*19 + "║")
    print("║" + " "*20 + "Bot Discord - Space News" + " "*13 + "║")
    print("╚" + "="*58 + "╝")
    
    try:
        # Teste de configuração (executar primeiro)
        await test_config()
        
        # Teste de feeds
        articles = await test_rss_feeds()
        
        # Teste de tradução
        if ENABLE_TRANSLATION:
            await test_translation(articles)
        
        # Teste de tracker
        test_sent_tracker()
        
        # Resumo
        print("\n" + "="*60)
        print("✅ TODOS OS TESTES CONCLUÍDOS!")
        print("="*60)
        print("\n📝 Próximos passos:")
        print("1. Se todos os testes passaram, seu bot está pronto!")
        print("2. Configure DISCORD_TOKEN se não estiver configurado")
        print("3. Execute: python main.py")
        print("4. Seu bot deve aparecer como 'Online' no Discord\n")
        
    except Exception as e:
        print(f"\n❌ ERRO: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(run_all_tests())
