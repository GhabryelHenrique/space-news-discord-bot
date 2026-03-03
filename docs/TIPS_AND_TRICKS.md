# 💡 Dicas e Boas Práticas

## Antes de Começar

### 🔐 Segurança

**⚠️ IMPORTANTE:**
- NUNCA compartilhe seu `DISCORD_TOKEN` com ninguém
- NUNCA coloque `.env` no repositório Git (já está no `.gitignore`)
- Se compartilhar seu projeto, sempre use `.env.example`
- Se vazar o token, [regenere no Discord Developer Portal](https://discord.com/developers/applications)

### 📋 Configuração

**Antes de executar `main.py`:**
1. ✅ Criou arquivo `.env`?
2. ✅ Preencheu `DISCORD_TOKEN`?
3. ✅ Preencheu `CHANNEL_ID_NOTICIAS`?
4. ✅ Preencheu `CHANNEL_ID_IOTD`?
5. ✅ Instalou dependências com `pip install -r requirements.txt`?

---

## Dicas para Melhor Experiência

### ⏰ Ajustes de Frequência

**Se muitos erros aparecem:**
```python
# Em config.py
CHECK_INTERVAL = 7200  # 2 horas em vez de 1
```

**Se quer verificar mais frequentemente (teste):**
```python
CHECK_INTERVAL = 300  # 5 minutos
```

### 🌐 Tradução

**Se a tradução está lenta:**
1. Desabilite em `.env`: `ENABLE_TRANSLATION=0`
2. Ou aumente o intervalo de verificação
3. A API de tradução é gratuita, mas possui limite

**Se quer traduzir para outro idioma:**
```env
# Mude em .env
TARGET_LANGUAGE=es  # Espanhol
TARGET_LANGUAGE=en  # Inglês
TARGET_LANGUAGE=fr  # Francês
```

### 📰 Feeds

**Se não quer receber uma fonte:**
- Comente ou remova em `config.py` na seção `RSS_FEEDS`

**Se quer adicionar novo feed:**
```python
'seu_novo_feed': {
    'url': 'https://exemplo.com/feed.xml',
    'channel_id': 'CHANNEL_ID_NOTICIAS',
    'frequency': 'hourly',
    'name': 'Nome do Feed'
}
```

### 💾 Histórico

**Se o arquivo `sent_items.json` ficar muito grande:**
```bash
# Windows
del sent_items.json

# Linux/Mac
rm sent_items.json
```
O arquivo será recriado e o bot começará a rastrear novamente.

---

## Monitoramento

### 📊 Ver Logs em Tempo Real

**No console do bot, você verá:**

✅ Mensagens verdes = Sucesso
```
✅ Notícia enviada: Novo descoberta em Marte...
```

⚠️ Mensagens amarelas = Avisa
```
⚠️ Feed indisponível temporariamente
```

❌ Mensagens vermelhas = Erro
```
❌ Erro ao conectar ao Discord: [motivo]
```

### 🖥️ Verificar Status

No Discord, use:
```
!status
```

Isso mostrará:
- ✅ Se está conectado
- 📊 Quantos feeds estão sendo monitorados
- 🔄 Intervalo de verificação
- 🌐 Se tradução está ativa

---

## Problemas Comuns e Soluções Rápidas

### "Bot aparece offline no Discord"
1. Verifique se `main.py` ainda está rodando
2. Verifique se há erros vermelhos no console
3. Tente reiniciar o bot

### "Nenhuma notícia foi enviada em 2 horas"
1. Todas as notícias já foram enviadas (é normal!)
2. Delete `sent_items.json` para começar novo reconto
3. Ou aguarde novas notícias aparecerem nos feeds

### "Tradução está em inglês"
1. Verifique se `ENABLE_TRANSLATION=1` em `.env`
2. Verifique sua conexão internet
3. Tente novamente em alguns minutos

### "Bot para de responder"
1. Pode ser que a API de RSS ou tradução caiu
2. Bot continua funcionando automaticamente
3. Tente `!noticias` para forçar verificação

---

## Comandos Úteis para Desenvolvimento

### Testar componentes
```bash
python test_components.py
```

### Ver versão do Python
```bash
python --version
```

### Ver dependências instaladas
```bash
pip list
```

### Atualizar uma dependência
```bash
pip install --upgrade discord.py
```

### Deletar cache Python (se tiver erro estranho)
```bash
# Windows
forfiles /S /M "__pycache__" /C "cmd /c rmdir @path"

# Linux/Mac
find . -type d -name __pycache__ -exec rm -r {} +
```

---

## Performance e Otimização

### 🚀 Deixar bot mais rápido

1. **Desativar tradução:**
   ```env
   ENABLE_TRANSLATION=0
   ```

2. **Aumentar intervalo:**
   ```python
   CHECK_INTERVAL = 7200  # 2 horas
   ```

3. **Reduzir feeds:**
   - Deixar apenas os principais em `config.py`

4. **Usar ambiente virtual:**
   ```bash
   python -m venv venv
   # Windows: venv\Scripts\activate
   # Linux/Mac: source venv/bin/activate
   ```

---

## Backup e Recuperação

### 💾 Fazer backup de suas configurações

```bash
# Copiar .env
copy .env .env.backup

# Copiar histórico de notícias
copy sent_items.json sent_items.backup.json
```

### 🔄 Restaurar de backup

```bash
copy .env.backup .env
copy sent_items.backup.json sent_items.json
```

---

## Upgrade e Manutenção

### 📦 Atualizar dependências

```bash
pip install -r requirements.txt --upgrade
```

### 🔄 Reiniciar o bot regularmente

É recomendável reiniciar o bot uma vez por semana para evitar memory leaks.

### 📝 Manter backup do projeto

Se tiver feito customizações, faça backup:
```bash
# Gzip backup (Linux/Mac)
tar -czf bot-backup-$(date +%Y%m%d).tar.gz .

# Zip backup (Windows)
# Use Windows Explorer > Send to > Compressed folder
```

---

## Recursos de Aprendizado

### 📚 Quer aprender mais?

- **Discord.py Docs:** https://discordpy.readthedocs.io/
- **Feedparser Guide:** https://feedparser.readthedocs.io/
- **Python Async/Await:** https://docs.python.org/3/library/asyncio.html
- **REST APIs:** https://restfulapi.net/

### 🎓 Para Iniciantes em Python

- **Python.org:** https://www.python.org/
- **Codecademy Python:** https://www.codecademy.com/
- **Real Python:** https://realpython.com/

---

## Comunidades e Suporte

### 💬 Comunidades úteis

- **Discord.py Community:** https://discord.gg/r3sSKJJ
- **Stack Overflow:** https://stackoverflow.com/questions/tagged/discord.py
- **GitHub Discussions:** https://github.com/Rapptz/discord.py/discussions

---

## Changelog

### Versão 1.0.0 (02/03/2024)
- ✅ Bot Discord funcional
- ✅ 5 feeds RSS monitorados
- ✅ Tradução automática
- ✅ Sistema de rastreamento
- ✅ Documentação completa

---

## Próximas Melhorias (Ideias)

Se quiser contribuir ou criar novas funcionalidades:

- [ ] Banco de dados SQLite
- [ ] Dashboard web
- [ ] Filtros por tema
- [ ] Sistema de votação
- [ ] Notificações por @mention
- [ ] Suporte a mais idiomas
- [ ] Customização por servidor

---

## Troubleshooting Rápido

| Symptoma | Causa Provável | Solução |
|----------|---|---|
| "Token inválido" | Token errado | Regenere no Discord Dev Portal |
| "Canal não encontrado" | ID errado | Use !status para confirmar |
| "Timeout" | Rede ruim | Reinicie o bot |
| "Memory leak" | Bot rodando muito tempo | Reinicie semanalmente |
| "Muitos erros" | API com problema | Aumente intervalo |

---

## Boas Práticas

✅ **FAÇA:**
- Fazer backup de `.env`
- Usar `.env` para configuração
- Manter bot atualizado
- Monitorar logs regularmente
- Reiniciar periodicamente
- Usar ambiente virtual

❌ **NÃO FAÇA:**
- Compartilhar o token
- Deixar `.env` em Git
- Deixar bot rodando sem monitoramento
- Ignorar erros persistentes
- Usar credenciais in-code

---

## Contato e Feedback

Se encontrou bug ou tem sugestão:
1. Verifique TROUBLESHOOTING.md
2. Procure em GitHub Issues
3. Relatar com detalhes e logs

---

**Boa programação! 🚀✨**
