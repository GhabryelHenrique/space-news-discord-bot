# 🚀 Guia Rápido de Início

## Pré-requisitos

- Python 3.8+ instalado
- Uma conta no Discord
- Um servidor Discord onde você é administrador

## 5 Passos para Começar

### 1️⃣ **Criar um Bot no Discord**

1. Vá para https://discord.com/developers/applications
2. Clique em **"New Application"** 
3. Dê um nome (ex: "Bot Noticias Espaco")
4. Vá para a seção **"Bot"** na barra lateral
5. Clique em **"Add Bot"**
6. Em **"TOKEN"**, clique em **Copy** (guarde este token!)

### 2️⃣ **Obter Permissões e Convite**

Ainda no Discord Developer Portal:

1. Vá para **"OAuth2"** > **"URL Generator"**
2. Em **Scopes**, marque: ✅ `bot`
3. Em **Permissions**, marque:
   - ✅ Send Messages
   - ✅ Embed Links
   - ✅ Read Messages/View Channels
4. Copie a URL gerada e abra no navegador
5. Selecione seu servidor e autorize

### 3️⃣ **Obter IDs dos Canais**

No Discord:

1. Ative **Modo de Desenvolvedor**: User Settings > Advanced > Developer Mode
2. Crie 2 canais (ou use existentes):
   - Um para notícias gerais (ex: #noticias-espaco)
   - Um para NASA IOTD (imagem do dia) (ex: #foto-do-dia)
3. Clique com botão direito em cada canal
4. Selecione **"Copy Channel ID"**
5. Anote ambos os IDs

### 4️⃣ **Configurar o Bot**

1. Abra o arquivo `.env.example`
2. Crie um novo arquivo chamado `.env` (ou renomeie o `.env.example`)
3. Edite com seus dados:

```env
DISCORD_TOKEN=seu_token_aqui_cole_aqui
CHANNEL_ID_NOTICIAS=123456789
CHANNEL_ID_IOTD=987654321
ENABLE_TRANSLATION=1
TARGET_LANGUAGE=pt-BR
BOT_PREFIX=!
```

4. Salve o arquivo

### 5️⃣ **Instalar e Executar**

#### Windows:
```bash
# Duplo clique em iniciar.bat
# OU no PowerShell/CMD:
python -m pip install -r requirements.txt
python main.py
```

#### Linux/Mac:
```bash
chmod +x iniciar.sh
./iniciar.sh
# OU manualmente:
pip install -r requirements.txt
python3 main.py
```

## ✅ Verificando se Está Funcionando

Você deve ver no console algo como:

```
✅ Bot conectado como: Bot Noticias Espaco#0000
📊 Verificando feeds a cada 60 minutos
🔄 Iniciando verificação de feeds...
```

E no Discord, o bot deve ter status "Online" 🟢

## 🎉 Pronto!

O bot vai:
1. Verificar feeds **a cada 1 hora** automaticamente
2. Enviar novas notícias para os canais configurados
3. **Traduzir automaticamente** para português
4. **Evitar duplicatas** inteligentemente

## 💡 Comandos Úteis

No Discord, você pode usar:

- `!noticias` - Força verificação imediata
- `!status` - Ver status do bot
- `!ajuda` - Ver menu de ajuda

## 🆘 Dúvidas?

- Verifique se o token está correto
- Verifique se os IDs dos canais estão certos
- Verifique se o bot tem permissões nos canais
- Veja o README.md para mais detalhes

## 🔗 Links Úteis

- [Discord Developer Portal](https://discord.com/developers/applications)
- [Discord.py Documentação](https://discordpy.readthedocs.io/)
- [Feeds Monitorados](README.md#feeds-monitorados)

---

**Divirta-se acompanhando as notícias do espaço! 🌌🚀**
