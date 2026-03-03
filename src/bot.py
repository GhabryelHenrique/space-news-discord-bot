"""
Bot Discord para enviar notícias de espaço de RSS feeds
Verifica novos itens a cada hora e envia para os canais configurados
"""

import discord
from discord.ext import commands, tasks
import logging
from datetime import datetime, timedelta
import asyncio

from .config import (
    BOT_PREFIX, DISCORD_TOKEN, CHANNEL_ID_NOTICIAS, CHANNEL_ID_IOTD, CHANNEL_ID_LOGS,
    ENABLE_TRANSLATION, TARGET_LANGUAGE, CHECK_INTERVAL, SENT_ITEMS_FILE,
    RSS_FEEDS
)
from .modules import RSSFetcher, Translator, SentItemsTracker

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Inicializar componentes
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=BOT_PREFIX, intents=intents)

rss_fetcher = RSSFetcher()
sent_tracker = SentItemsTracker(SENT_ITEMS_FILE)
translator = Translator()

# Rastreador de última verificação (para IOTD diária)
last_iotd_check = None


async def log_to_discord(message: str, level: str = "INFO"):
    """
    Envia logs para o canal de logs do Discord
    
    Args:
        message: Mensagem de log
        level: Nível de log (INFO, WARNING, ERROR, SUCCESS)
    """
    if CHANNEL_ID_LOGS == 0:
        return
    
    try:
        channel = bot.get_channel(CHANNEL_ID_LOGS)
        if channel is None:
            logger.warning(f"Canal de logs não encontrado: {CHANNEL_ID_LOGS}")
            return
        
        # Cores e emojis por nível
        level_config = {
            "INFO": {"emoji": "ℹ️", "color": discord.Color.blue()},
            "WARNING": {"emoji": "⚠️", "color": discord.Color.orange()},
            "ERROR": {"emoji": "❌", "color": discord.Color.red()},
            "SUCCESS": {"emoji": "✅", "color": discord.Color.green()}
        }
        
        config = level_config.get(level, level_config["INFO"])
        
        embed = discord.Embed(
            description=f"{config['emoji']} {message}",
            color=config["color"],
            timestamp=datetime.now()
        )
        embed.set_footer(text="Bot de Notícias de Espaço")
        
        await channel.send(embed=embed)
    except Exception as e:
        logger.error(f"Erro ao enviar log para Discord: {e}")


@bot.event
async def on_ready():
    """Evento disparado quando o bot fica pronto"""
    logger.info(f'{bot.user} conectado com sucesso!')
    print(f'\n✅ Bot conectado como: {bot.user}')
    print(f'📊 Verificando feeds a cada {CHECK_INTERVAL // 60} minutos\n')
    
    # Enviar log de conexão
    await log_to_discord(
        f"**Bot conectado com sucesso!**\n"
        f"Usuário: {bot.user}\n"
        f"Verificação a cada {CHECK_INTERVAL // 60} minutos\n"
        f"Feeds monitorados: {len(RSS_FEEDS)}",
        "SUCCESS"
    )
    
    # Inicia a tarefa de verificação de feeds
    if not check_feeds.is_running():
        check_feeds.start()


@tasks.loop(minutes=60)
async def check_feeds():
    """
    Tarefa que verifica os RSS feeds a cada hora
    """
    logger.info("🔄 Iniciando verificação de feeds...")
    
    try:
        # Fazer fetch de todos os feeds
        all_articles = await rss_fetcher.fetch_all_feeds(RSS_FEEDS)
        
        articles_to_send = []
        
        # Processar artigos de todos os feeds
        for feed_key, articles in all_articles.items():
            feed_config = RSS_FEEDS[feed_key]
            
            for article in articles:
                # Verificar se o artigo já foi enviado
                if not sent_tracker.is_sent(article['id']):
                    # Verificação especial para IOTD (apenas 1 por dia)
                    if feed_key == 'nasa_iotd':
                        global last_iotd_check
                        now = datetime.now()
                        
                        if last_iotd_check is None or (now - last_iotd_check).days >= 1:
                            articles_to_send.append((article, feed_config))
                            last_iotd_check = now
                    else:
                        articles_to_send.append((article, feed_config))
        
        # Enviar artigos para Discord
        if articles_to_send:
            logger.info(f"📨 Enviando {len(articles_to_send)} nova(s) notícia(s)...")
            await log_to_discord(
                f"**Verificação de Feeds Concluída**\n"
                f"Notícias novas: {len(articles_to_send)}\n"
                f"Hora: {datetime.now().strftime('%H:%M:%S')}",
                "SUCCESS"
            )
            await send_articles_to_discord(articles_to_send)
        else:
            logger.info("✅ Nenhuma notícia nova encontrada")
            
    except Exception as e:
        logger.error(f"❌ Erro ao verificar feeds: {e}")
        await log_to_discord(
            f"**Erro ao verificar feeds:**\n```\n{str(e)}\n```",
            "ERROR"
        )


async def send_articles_to_discord(articles_and_configs: list):
    """
    Envia artigos para os canais do Discord
    
    Args:
        articles_and_configs: Lista de tuplas (article, config)
    """
    for article, feed_config in articles_and_configs:
        try:
            # Obter o canal
            channel_id_key = feed_config['channel_id']
            
            # Resolver o ID do canal
            if channel_id_key == 'CHANNEL_ID_IOTD':
                channel_id = CHANNEL_ID_IOTD
            elif channel_id_key == 'CHANNEL_ID_NOTICIAS':
                channel_id = CHANNEL_ID_NOTICIAS
            else:
                channel_id = int(channel_id_key)
            
            channel = bot.get_channel(channel_id)
            
            if channel is None:
                logger.warning(f"Canal não encontrado: {channel_id}. Certifique-se que o ID está correto")
                continue
            
            # Traduzir título e resumo se habilitado
            title = article['title']
            summary = article['summary'][:500]  # Limitar a 500 caracteres
            
            if ENABLE_TRANSLATION and article['source'] != 'Space Today Brasil':
                # Não traduzir se já está em português
                logger.info(f"🌐 Traduzindo: {article['source']}")
                title, summary = await translator.translate_title_and_summary(
                    title, summary, TARGET_LANGUAGE
                )
                logger.info(f"📝 Título traduzido: {title[:60]}...")
                await asyncio.sleep(1)  # Delay pequeno entre requisições
            else:
                logger.info(f"⏭️ Pulando tradução para: {article['source']}")
            
            # Verificar se é IOTD (Image of the Day)
            is_iotd = feed_config['name'] == 'NASA - Imagem do Dia'
            
            # Criar embed da notícia
            if is_iotd and article.get('image_url'):
                # Para IOTD: foco na imagem
                embed = discord.Embed(
                    title=title,
                    url=article['link'],
                    color=discord.Color.gold(),
                    timestamp=datetime.now()
                )
                embed.set_image(url=article['image_url'])
                embed.set_footer(text="🔭 NASA - Imagem do Dia")
                # Adicionar resumo se houver
                if summary:
                    embed.add_field(name="Descrição", value=summary[:1024], inline=False)
            else:
                # Para notícias normais: descrição com imagem ao lado
                embed = discord.Embed(
                    title=title,
                    description=summary,
                    url=article['link'],
                    color=discord.Color.blue(),
                    timestamp=datetime.now()
                )
                embed.set_author(name=feed_config['name'])
                embed.set_footer(text=f"Fonte: {article['source']}")
                
                # Adicionar imagem se disponível
                if article.get('image_url'):
                    embed.set_image(url=article['image_url'])
            
            # Enviar para Discord
            await channel.send(embed=embed)
            
            # Marcar como enviado
            sent_tracker.mark_as_sent(article['id'], article['title'], article['source'])
            
            logger.info(f"✅ Notícia enviada: {article['title'][:60]}...")
            await log_to_discord(
                f"**Notícia Enviada** - {feed_config['name']}\n{article['title'][:80]}...",
                "SUCCESS"
            )
            
            # Pequeno delay entre mensagens para não rate limit
            await asyncio.sleep(2)
            
        except Exception as e:
            logger.error(f"❌ Erro ao enviar artigo: {e}")
            await log_to_discord(
                f"**Erro ao enviar notícia:**\n```\n{str(e)[:200]}\n```",
                "ERROR"
            )


@bot.command(name='noticias')
async def noticias_command(ctx):
    """Comando para forçar verificação de feeds"""
    logger.info(f"Comando /noticias executado por {ctx.author}")
    await log_to_discord(
        f"**Comando executado:** `!noticias`\nUsuário: {ctx.author}",
        "INFO"
    )
    await ctx.send("🔄 Verificando feeds agora...")
    
    try:
        all_articles = await rss_fetcher.fetch_all_feeds(RSS_FEEDS)
        
        total_new = 0
        for feed_key, articles in all_articles.items():
            for article in articles:
                if not sent_tracker.is_sent(article['id']):
                    total_new += 1
        
        if total_new > 0:
            await ctx.send(f"📨 {total_new} notícia(s) nova(s) encontrada(s)! Verificar em breve...")
        else:
            await ctx.send("✅ Nenhuma notícia nova no momento!")
            
    except Exception as e:
        await ctx.send(f"❌ Erro ao verificar feeds: {e}")
        logger.error(f"Erro no comando noticias: {e}")
        await log_to_discord(
            f"**Erro no comando !noticias:**\n```\n{str(e)}\n```",
            "ERROR"
        )


@bot.command(name='status')
async def status_command(ctx):
    """Comando para ver o status do bot"""
    embed = discord.Embed(
        title="Status do Bot de Notícias 🚀",
        color=discord.Color.green()
    )
    
    embed.add_field(name="Feeds Monitorados", value=len(RSS_FEEDS), inline=False)
    embed.add_field(name="Intervalo de Verificação", value=f"{CHECK_INTERVAL // 60} minutos", inline=False)
    embed.add_field(name="Tradução Ativa", value="✅ Sim" if ENABLE_TRANSLATION else "❌ Não", inline=False)
    embed.add_field(name="Idioma Alvo", value=TARGET_LANGUAGE, inline=False)
    embed.add_field(name="Notícias Rastreadas", value=len(sent_tracker.sent_items), inline=False)
    
    feeds_info = "\n".join([f"• {info['name']}" for info in RSS_FEEDS.values()])
    embed.add_field(name="Feeds", value=feeds_info, inline=False)
    
    await ctx.send(embed=embed)


@bot.command(name='ajuda')
async def help_command(ctx):
    """Comando para mostrar ajuda"""
    embed = discord.Embed(
        title="Ajuda - Bot de Notícias de Espaço 🌌",
        description="Comandos disponíveis:",
        color=discord.Color.blurple()
    )
    
    embed.add_field(name=f"{BOT_PREFIX}noticias", value="Força a verificação de novos feeds", inline=False)
    embed.add_field(name=f"{BOT_PREFIX}status", value="Mostra o status do bot", inline=False)
    embed.add_field(name=f"{BOT_PREFIX}ajuda", value="Mostra esta mensagem", inline=False)
    
    embed.set_footer(text="Bot de Notícias de Espaço - Verificação automática a cada hora 🔄")
    
    await ctx.send(embed=embed)


async def main():
    """Função principal"""
    try:
        logger.info("Iniciando bot Discord...")
        await bot.start(DISCORD_TOKEN)
    except discord.errors.LoginFailure:
        logger.error("❌ Erro de autenticação! Verifique seu DISCORD_TOKEN no arquivo .env")
    except Exception as e:
        logger.error(f"❌ Erro ao iniciar bot: {e}")


if __name__ == "__main__":
    asyncio.run(main())
