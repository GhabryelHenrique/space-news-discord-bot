# 🔧 Guia de Solução de Problemas

## Problema: "DISCORD_TOKEN não configurado"

**Solução:**
1. Verifique se o arquivo `.env` existe na pasta raiz do projeto
2. Verifique se `DISCORD_TOKEN=` está com o valor do seu token
3. O token deve ser uma sequência longa (ex: `NDcyNzI3OTMyODI5NzI2...`)
4. Certifique-se de que não há espaços antes ou depois do token

```env
# ❌ ERRADO
DISCORD_TOKEN = seu_token_aqui
DISCORD_TOKEN=seu_token_aqui  # com espaço depois

# ✅ CORRETO
DISCORD_TOKEN=seu_token_aqui_sem_espacos
```

---

## Problema: "discord.ext.commands.errors.CommandNotFound"

**Causa:** O bot não reconhece o comando

**Solução:**
1. Verifique o prefixo (padrão é `!`)
2. Use `!comando` e não `comando`
3. Exemplo correto: `!noticias`, `!status`

---

## Problema: "Channel not found" ou "Forbidden"

**Causa:** IDs dos canais incorretos ou bot sem permissões

**Solução:**
1. **Verificar IDs dos canais:**
   - No Discord, ative Modo de Desenvolvedor
   - Clique com botão direito no canal
   - Copie o ID do canal
   - Cole em `.env` nos campos `CHANNEL_ID_NOTICIAS` ou `CHANNEL_ID_IOTD`

2. **Verificar permissões do bot:**
   - Vá para o servidor Discord
   - Clique em Configurações > Funções
   - Encontre a função do bot
   - Conceda permissões: Send Messages, Embed Links

3. **Testar com comando:**
   ```
   !status  # Se funcionar, os canais estão ok
   ```

---

## Problema: "Nenhuma notícia é enviada"

**Causas possíveis:**

### 1. Bot não está rodando
```bash
# Verifique no console se vê:
✅ Bot conectado como: seu_bot_name#0000
🔄 Iniciando verificação de feeds...
```

### 2. Feeds não estão carregando
- **Verificar logs:** Procure por mensagens vermelhas de erro
- **Verificar internet:** Teste sua conexão
- **Testar feeds manualmente:**
  ```bash
  # Abra em um navegador:
  https://www.nasa.gov/feeds/iotd-feed/
  https://www.nasa.gov/feed/
  # Se não carregar, o feed pode estar inacessível
  ```

### 3. Todas as notícias já foram enviadas
- O bot rastreia as notícias para evitar duplicatas
- Limite do arquivo `sent_items.json` pode ter sido atingido
- **Solução:** Deletar `sent_items.json` para começar do zero
  ```bash
  del sent_items.json  # Windows
  rm sent_items.json   # Linux/Mac
  ```

---

## Problema: "ModuleNotFoundError" ou "No module named"

**Causa:** Dependências não instaladas

**Solução:**
```bash
# Instalar dependências
pip install -r requirements.txt

# Ou se usar Python 3
pip3 install -r requirements.txt
```

**Alternativo:**
```bash
# Criar ambiente virtual (recomendado)
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

---

## Problema: Tradução não funciona

**Causa:** Serviço de tradução indisponível

**Solução:**

### 1. Desativar tradução
No arquivo `.env`:
```env
ENABLE_TRANSLATION=0
```

### 2. Verificar conectividade
A tradução usa a API gratuita LibreTranslate. Se não funcionar:
- Verifique sua conexão com internet
- Tente novamente em alguns minutos
- Desative e habilite novamente

### 3. Limitar tamanho do texto
Textos muito longos podem falhar. Edite em `main.py`:
```python
summary = article['summary'][:300]  # reduza de 500 para 300
```

---

## Problema: "Timeout" ao conectar

**Causa:** Conexão lenta ou problema com Discord

**Solução:**
1. Verifique sua conexão com internet
2. Tente usar um proxy se em rede corporativa
3. Aguarde alguns segundos e tente novamente
4. Verifique se o [Discord está funcionando](https://discordstatus.com/)

---

## Problema: Bot fica online mas sem responder

**Verificar:**
1. **Se a tarefa de verificação está rodando:**
   ```bash
   No console você deve ver "🔄 Iniciando verificação de feeds..."
   a cada hora
   ```

2. **Se o .env está correto:**
   - Bot não inicia sem DISCORD_TOKEN válido
   - Se iniciou, o token está ok

3. **Forçar verificação:**
   ```
   !noticias  # Deve responder com "Verificando feeds agora..."
   ```

---

## Problema: RSS feeds dão erro 403/429

**Causa:** Limite de requisições atingido

**Solução:**
1. Aumente o intervalo de verificação em `config.py`:
   ```python
   CHECK_INTERVAL = 7200  # 2 horas em vez de 1
   ```

2. Reduza o número de feeds
3. Verifique se o servidor do feed está funcionando

---

## Problema: Muitos erros de "Rate Limit"

**Causa:** Bot enviando muitas mensagens rapidamente

**Solução:**
- Já vem configurado com delays no `main.py` (2 segundos entre mensagens)
- Se persistir, aumente em `main.py`:
  ```python
  await asyncio.sleep(5)  # Aumentar de 2 para 5 segundos
  ```

---

## Problema: Arquivo enviado.json fica muito grande

**Causa:** Muitas notícias já enviadas

**Solução:**
```bash
# Deletar e começar novamente (perderá histórico)
del sent_items.json  # Windows
rm sent_items.json   # Linux/Mac
```

O arquivo será recriado automaticamente.

---

## Problema: Bot recebe comando mas não responde

**Verificar:**
1. Se o bot tem permissão de "Send Messages" no canal
2. Se o bot está online (status verde no Discord)
3. Executar `!status` para confirmar que está respondendo

---

## Logs Úteis para Debug

Para análise mais profunda, ative logs detalhados. Em `main.py`, mude:

```python
logging.basicConfig(
    level=logging.DEBUG,  # Mude de INFO para DEBUG
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

Isso mostrará mais detalhes de cada operação.

---

## Checklist de Verificação

- [ ] Python 3.8+ instalado (`python --version`)
- [ ] Arquivo `.env` existe e está preenchido
- [ ] `DISCORD_TOKEN` está correto
- [ ] `CHANNEL_ID_NOTICIAS` é um ID válido
- [ ] `CHANNEL_ID_IOTD` é um ID válido
- [ ] Dependências instaladas (`pip list | grep discord`)
- [ ] Bot é administrador do servidor
- [ ] Bot tem permissões nos canais
- [ ] Bot está online no Discord
- [ ] Sem erro de conexão no console

---

## Ainda com problema?

1. **Verifique os logs no console** - procure por mensagens vermelhas
2. **Copie a mensagem de erro** completa
3. **Verifique seu `.env`** - não compartilhe o token!
4. **Tente reiniciar o bot** - às vezes isso resolve wonders

Se nada funcionar, você pode:
- Recriando o arquivo `.env` do `.env.example`
- Deletando `sent_items.json` e começando do zero
- Reinstalando as dependências: `pip install -r requirements.txt --force-reinstall`

---

**Boa sorte! 🚀**
