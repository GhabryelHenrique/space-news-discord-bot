# 🗺️ Índice do Projeto - Bot Discord de Notícias de Espaço

Bem-vindo! Aqui está o mapa para navegar todo o projeto. Clique nos links abaixo para ir aos arquivos desejados.

## 🚀 COMEÇAR AQUI

👉 **Iniciante?** Comece pelo [QUICK_START.md](QUICK_START.md) - 5 passos simples!

👉 **Quer entender tudo?** Leia [README.md](README.md) - Documentação completa

---

## 📚 Documentação Principal

| Arquivo | Descrição | Para Quem |
|---------|-----------|-----------|
| **[QUICK_START.md](QUICK_START.md)** | Guia em 5 passos para começar | ⭐ Iniciantes |
| **[README.md](README.md)** | Documentação completa detalhada | 📖 Todos |
| **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** | Resumo do que foi criado | 📋 Visão geral |
| **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** | Solução de problemas | 🔧 Com erro? |
| **[DEPLOYMENT.md](DEPLOYMENT.md)** | Como deixar rodando 24/7 | 🚀 Produção |
| **[ADVANCED_CONFIG.md](ADVANCED_CONFIG.md)** | Customizações avançadas | ⚙️ Avançado |

---

## 💻 Código do Bot

| Arquivo | Propósito | Editar? |
|---------|-----------|---------|
| **[main.py](main.py)** | Bot principal - EXECUTE ESTE | ✋ Não (a menos que customizar) |
| **[config.py](config.py)** | Configurações dos feeds | 👌 Se adicionar feeds |
| **[rss_fetcher.py](rss_fetcher.py)** | Download e parse de feeds RSS | ✋ Não |
| **[translator.py](translator.py)** | Tradução automática | ✋ Não |
| **[sent_tracker.py](sent_tracker.py)** | Rastreamento de notícias | ✋ Não |

---

## ⚙️ Arquivos de Configuração

| Arquivo | É Obrigatório? | Ação Necessária |
|---------|---|---|
| **[.env](.env)** | ✅ SIM | Criar a partir de `.env.example` e editar |
| **[.env.example](.env.example)** | 📖 Referência | Copie para `.env` |
| **[requirements.txt](requirements.txt)** | ✅ SIM | `pip install -r requirements.txt` |
| **[requirements-dev.txt](requirements-dev.txt)** | ❌ Opcional | Para desenvolvimento |
| **[.gitignore](.gitignore)** | 📋 Git | Não editar (já vem configurado) |

---

## 📁 Scripts e Ferramentas

| Arquivo | Sistema | Como Usar |
|---------|---------|-----------|
| **[iniciar.bat](iniciar.bat)** | 🪟 Windows | Duplo clique ou `iniciar.bat` |
| **[iniciar.sh](iniciar.sh)** | 🐧 Linux/Mac | `chmod +x iniciar.sh && ./iniciar.sh` |
| **[test_components.py](test_components.py)** | 🧪 Teste | `python test_components.py` |

---

## 📊 Dados

| Arquivo | Use Para |
|---------|----------|
| **[sent_items.json](sent_items.json)** | Histórico automático de notícias enviadas |

---

## 🎯 Fluxo de Configuração

```
1. Ler QUICK_START.md
   ↓
2. Copiar .env.example para .env
   ↓
3. Editar .env com seus dados
   ↓
4. Instalar dependências (requirements.txt)
   ↓
5. Executar test_components.py (opcional)
   ↓
6. Executar main.py
   ↓
7. Ver bot online no Discord
```

---

## 🔍 Encontrar Respostas para...

### "Como faço para...?"

| Pergunta | Arquivo |
|----------|---------|
| Começar rápido? | [QUICK_START.md](QUICK_START.md) |
| Entender tudo? | [README.md](README.md) |
| Deixar rodando 24h? | [DEPLOYMENT.md](DEPLOYMENT.md) |
| Customizar o bot? | [ADVANCED_CONFIG.md](ADVANCED_CONFIG.md) |
| Adicionar novo feed? | [ADVANCED_CONFIG.md#1-intervalo-de-verificação](ADVANCED_CONFIG.md) |
| Desabilitar tradução? | [README.md#configuração-avançada](README.md) |
| Testar sem Discord? | [test_components.py](test_components.py) |

### "Tenho um problema..."

| Problema | Solução |
|----------|---------|
| "Token não está configurado" | [TROUBLESHOOTING.md#problema-discord_token](TROUBLESHOOTING.md) |
| "Canal não encontrado" | [TROUBLESHOOTING.md#problema-channel-not-found](TROUBLESHOOTING.md) |
| "Nenhuma notícia é enviada" | [TROUBLESHOOTING.md#problema-nenhuma-notícia](TROUBLESHOOTING.md) |
| "ModuleNotFoundError" | [TROUBLESHOOTING.md#problema-moduleerror](TROUBLESHOOTING.md) |
| "Tradução não funciona" | [TROUBLESHOOTING.md#problema-tradução](TROUBLESHOOTING.md) |
| Qualquer outro erro | [TROUBLESHOOTING.md](TROUBLESHOOTING.md) |

---

## 📈 Sequência Recomendada de Leitura

### Para Iniciantes
1. [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Entender o que foi criado
2. [QUICK_START.md](QUICK_START.md) - Começar rapidinho
3. [README.md](README.md) - Aprofundar conhecimento
4. [QUALITY.md](TROUBLESHOOTING.md) - Se tiver dúvidas

### Para Desenvolvedores
1. [README.md](README.md) - Overview
2. [config.py](config.py) - Entender configurações
3. [ADVANCED_CONFIG.md](ADVANCED_CONFIG.md) - Opcções de customização
4. [main.py](main.py) - Estrutura do código
5. [DEPLOYMENT.md](DEPLOYMENT.md) - Produção

### Para DevOps
1. [DEPLOYMENT.md](DEPLOYMENT.md) - Todas as opções de deploy
2. [ADVANCED_CONFIG.md](ADVANCED_CONFIG.md) - Customizações
3. [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - Problemas em produção

---

## ✅ Checklist Rápido

- [ ] Li [QUICK_START.md](QUICK_START.md)
- [ ] Criei arquivo `.env` a partir de `.env.example`
- [ ] Configurei `DISCORD_TOKEN` no `.env`
- [ ] Configurei `CHANNEL_ID_NOTICIAS` no `.env`
- [ ] Configurei `CHANNEL_ID_IOTD` no `.env`
- [ ] Instalei dependências: `pip install -r requirements.txt`
- [ ] Testei: `python test_components.py`
- [ ] Executei main.py e bot está online
- [ ] Testei comando `!status` no Discord
- [ ] Li [README.md](README.md) para mais detalhes

---

## 🆘 Ajuda Rápida

**Não sabe onde começar?**
→ Leia [QUICK_START.md](QUICK_START.md) Agora!

**Tem um problema?**
→ Procure em [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

**Quer customizar?**
→ Veja [ADVANCED_CONFIG.md](ADVANCED_CONFIG.md)

**Quer deixar rodando 24h?**
→ Siga [DEPLOYMENT.md](DEPLOYMENT.md)

**Quer entender tudo?**
→ Leia [README.md](README.md)

---

## 📞 Estrutura de Suporte

1. **Primeiro:** Procure no [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
2. **Depois:** Leia o [README.md](README.md) completo
3. **Depois:** Verifique [ADVANCED_CONFIG.md](ADVANCED_CONFIG.md)
4. **Enfim:** Revise seu [.env](.env) (sem compartilhar o token!)

---

## 🌟 Dicas Importantes

💡 **A maioria dos problemas são configuração do `.env`**
- Verifique se o token está correto
- Verifique se os IDs dos canais estão certos

💡 **Primeiro teste local com `test_components.py`**
```bash
python test_components.py
```

💡 **Veja os logs no console**
- Procure por mensagens vermelhas (erros)
- Procure por mensagens verdes (sucesso)

💡 **Divida o trabalho em passos**
1. Setup
2. Teste
3. Deploy
4. Customização

---

## 🎓 Estrutura de Aprendizado

```
Nível 1: Iniciante
├─ Ler QUICK_START.md
├─ Configurar .env
└─ Executar main.py

Nível 2: Intermediário
├─ Ler README.md completo
├─ Entender os feeds
└─ Testar com test_components.py

Nível 3: Avançado
├─ Ler ADVANCED_CONFIG.md
├─ Customizar config.py
└─ Modificar código

Nível 4: Produção
├─ Ler DEPLOYMENT.md
├─ Configurar serviço
└─ Monitorar logs
```

---

## 📊 Arquivos por Tipo

### 📖 Documentação (6 arquivos)
- QUICK_START.md
- README.md
- PROJECT_SUMMARY.md
- TROUBLESHOOTING.md
- DEPLOYMENT.md
- ADVANCED_CONFIG.md

### 💾 Código Python (5 arquivos)
- main.py (bot principal)
- config.py (configuração)
- rss_fetcher.py (RSS)
- translator.py (tradução)
- sent_tracker.py (rastreamento)

### ⚙️ Configuração (4 arquivos)
- .env.example (exemplo)
- .env (CRIAR - sua config)
- requirements.txt (dependências)
- requirements-dev.txt (dev)

### 🔧 Scripts (3 arquivos)
- iniciar.bat (Windows)
- iniciar.sh (Linux/Mac)
- test_components.py (testes)

### 📋 Outros (2 arquivos)
- .gitignore (Git)
- sent_items.json (histórico)

---

## 🔗 Links Úteis

- [Discord Developer Portal](https://discord.com/developers/applications) - Para criar seu bot
- [Discord.py Docs](https://discordpy.readthedocs.io/) - Documentação da biblioteca
- [Feedparser Docs](https://feedparser.readthedocs.io/) - Parser RSS
- [LibreTranslate API](https://libretranslate.de/) - API de tradução

---

## 🎯 Objetivo Final

Ao final, você terá um bot Discord que:
✅ Monitora 5 feeds de notícias de espaço
✅ Traduz automaticamente para português
✅ Envia mensagens em embeds bonitos
✅ Verifica cada 1 hora
✅ Evita duplicatas
✅ Roda 24/7 se desejar

---

**Vamos começar? 👉 Abra [QUICK_START.md](QUICK_START.md) agora!**

---

*Última atualização: 02/03/2024*  
*Versão do Projeto: 1.0.0*  
*Status: ✅ Pronto para uso*
