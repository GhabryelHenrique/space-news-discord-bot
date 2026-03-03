# 🚀 Guia de Deployment e Execução 24/7

Como deixar seu bot rodar continuamente em diferentes sistemas.

## Opção 1: Windows - Task Scheduler

### Criar um Task que executa automaticamente

1. **Abrir Task Scheduler:**
   - Pressione `Win + R`
   - Digite `taskschd.msc`
   - Pressione Enter

2. **Criar nova tarefa:**
   - Clique em "Create Basic Task..." no painel direito
   - Nome: "Bot Discord Noticias Espaco"
   - Descrição: "Bot que envia notícias de espaço"

3. **Configurar trigger:**
   - Clique em "At Startup"
   - Clique Next

4. **Configurar ação:**
   - Selecione "Start a program"
   - Program/script: `C:\caminho\para\seu\python.exe`
   - Add arguments: `main.py`
   - Start in: `C:\caminho\do\seu\bot-noticias-space`
   - Clique Next

5. **Finalizar:**
   - ✓ Run with highest privileges (marque)
   - Clique Finish

### Alternativa: Usar arquivo .bat

Criar arquivo `run_bot.bat`:
```batch
@echo off
cd C:\caminho\do\seu\bot-noticias-space
python main.py
```

Agendar via Task Scheduler para executar este arquivo ao iniciar.

---

## Opção 2: Linux - Systemd Service

### Criar arquivo de serviço

1. **Criar arquivo:** `/etc/systemd/system/bot-noticias.service`

```ini
[Unit]
Description=Bot Discord - Noticias de Espaco
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=seu_usuario
WorkingDirectory=/home/seu_usuario/bot-noticias-space
ExecStart=/usr/bin/python3 /home/seu_usuario/bot-noticias-space/main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

2. **Recarregar systemd:**
```bash
sudo systemctl daemon-reload
```

3. **Habilitar e iniciar:**
```bash
# Iniciar o serviço
sudo systemctl start bot-noticias

# Habilitar para iniciar automaticamente
sudo systemctl enable bot-noticias

# Ver status
sudo systemctl status bot-noticias

# Ver logs
sudo journalctl -u bot-noticias -f
```

---

## Opção 3: Mac - LaunchAgent

### Criar arquivo de launch

1. **Criar arquivo:** `~/Library/LaunchAgents/com.bot.noticias.plist`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.bot.noticias</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/local/bin/python3</string>
        <string>/Users/seu_usuario/bot-noticias-space/main.py</string>
    </array>
    <key>WorkingDirectory</key>
    <string>/Users/seu_usuario/bot-noticias-space</string>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
    <key>StandardErrorPath</key>
    <string>/tmp/bot-noticias.err</string>
    <key>StandardOutPath</key>
    <string>/tmp/bot-noticias.log</string>
</dict>
</plist>
```

2. **Carregar o agent:**
```bash
launchctl load ~/Library/LaunchAgents/com.bot.noticias.plist
```

3. **Ver status:**
```bash
launchctl list | grep bot.noticias
```

---

## Opção 4: Docker

### Criar Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copiar arquivos
COPY requirements.txt .
COPY . .

# Instalar dependências
RUN pip install --no-cache-dir -r requirements.txt

# Executar bot
CMD ["python", "main.py"]
```

### Criar docker-compose.yml

```yaml
version: '3.8'

services:
  bot:
    build: .
    container_name: bot-noticias-espaco
    environment:
      - DISCORD_TOKEN=${DISCORD_TOKEN}
      - CHANNEL_ID_NOTICIAS=${CHANNEL_ID_NOTICIAS}
      - CHANNEL_ID_IOTD=${CHANNEL_ID_IOTD}
      - ENABLE_TRANSLATION=1
      - TARGET_LANGUAGE=pt-BR
    restart: always
    volumes:
      - ./sent_items.json:/app/sent_items.json
```

### Executar com Docker

```bash
# Build
docker build -t bot-noticias:latest .

# Run
docker run -d \
  --name bot-noticias \
  -e DISCORD_TOKEN=seu_token \
  -e CHANNEL_ID_NOTICIAS=123456789 \
  -e CHANNEL_ID_IOTD=987654321 \
  -v $(pwd)/sent_items.json:/app/sent_items.json \
  --restart always \
  bot-noticias:latest

# Com docker-compose
docker-compose up -d
```

---

## Opção 5: Sempre Ativo no Windows (sem fechar terminal)

### Usar nssm (NSSM - Non-Sucking Service Manager)

1. **Download NSSM:** https://nssm.cc/download
2. **Extrair** para `C:\Program Files\nssm`
3. **Abrir CMD como Admin:**

```cmd
nssm install bot-noticias "C:\Program Files\Python311\python.exe" "C:\caminho\do\bot\main.py"
nssm start bot-noticias
```

---

## Opção 6: Servidor VPS (Recomendado para Produção)

### Setup em VPS Linux (Ubuntu/Debian)

1. **SSH no servidor:**
```bash
ssh usuario@seu_vps.com
```

2. **Instalar dependências:**
```bash
sudo apt update
sudo apt install python3 python3-pip git
```

3. **Clonar/baixar projeto:**
```bash
git clone seu_repo.git bot-noticias-space
cd bot-noticias-space
```

4. **Criar ambiente virtual:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

5. **Configurar .env:**
```bash
nano .env
# Adicionar dados
# Salvar com Ctrl+X, Y, Enter
```

6. **Criar serviço systemd** (veja seção "Opção 2" acima)

7. **Iniciar:**
```bash
sudo systemctl start bot-noticias
sudo systemctl enable bot-noticias
```

---

## Monitoramento e Logs

### Ver logs em tempo real

**Linux (Systemd):**
```bash
sudo journalctl -u bot-noticias -f
```

**Windows (Task Scheduler):**
```cmd
# Ver pasta de logs
dir %LOCALAPPDATA%\bot-noticias\logs
```

**Docker:**
```bash
docker logs -f bot-noticias
```

### Reiniciar automaticamente se cair

- **Linux:** Use `Restart=always` no arquivo `.service`
- **Windows:** Configure no Task Scheduler com trigger "On a schedule"
- **Mac:** Use `KeepAlive` no plist
- **Docker:** Use `restart: always` no docker-compose

---

## Variáveis de Ambiente em Produção

Para máxima segurança:

1. **Não use arquivo `.env`** em produção
2. **Use variáveis de sistema:**

**Linux/Mac:**
```bash
export DISCORD_TOKEN="seu_token"
export CHANNEL_ID_NOTICIAS="123456789"
python main.py
```

**Windows:**
```cmd
set DISCORD_TOKEN=seu_token
set CHANNEL_ID_NOTICIAS=123456789
python main.py
```

3. **Ou use um gerenciador de secrets:**
   - AWS Secrets Manager
   - Azure Key Vault
   - HashiCorp Vault

---

## Health Check

Adicione verificação de saúde. Em um arquivo `healthcheck.py`:

```python
import aiohttp
import asyncio

async def check_bot_health():
    """
    Endpoint HTTP simples para verificar se o bot está rodando
    Úteis para orchestradores como Kubernetes
    """
    from aiohttp import web
    
    async def health(request):
        return web.json_response({'status': 'healthy'})
    
    app = web.Application()
    app.router.add_get('/health', health)
    
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, 'localhost', 8080)
    await site.start()

# Executar junto com o bot
asyncio.run(check_bot_health())
```

---

## Performance e Otimização

1. **Aumentar intervalo se muitos erros:**
```python
CHECK_INTERVAL = 7200  # 2 horas em vez de 1
```

2. **Limitar feeds se necessário:**
```python
# Em config.py, deixar apenas os principais
RSS_FEEDS = {
    'nasa_general': {...},
    'space_com': {...},
}
```

3. **Desabilitar tradução em producção:**
```env
ENABLE_TRANSLATION=0
```

---

## Checklist de Deployment

- [ ] Python 3.8+ instalado no servidor
- [ ] Arquivo `.env` configurado com tokens seguros
- [ ] `sent_items.json` persistente e com permissões corretas
- [ ] Serviço configurado para reiniciar automaticamente
- [ ] Logs configurados para monitoramento
- [ ] Firewall permite conexão com Discord
- [ ] Conexão com internet estável
- [ ] Backup dos dados de configuração
- [ ] Monitoramento em lugar (uptime, logs)
- [ ] Plano de recuperação em caso de falha

---

**Seu bot agora pode rodar 24/7! 🚀**
