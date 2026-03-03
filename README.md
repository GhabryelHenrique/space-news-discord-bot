# 🚀 Bot Discord de Notícias de Espaço

Monitora feeds RSS de notícias espaciais e envia para seu Discord com **tradução automática para português!**

> **Projeto reorganizado com arquitetura profissional!** 📁  
> Para detalhes da reorganização, veja [MIGRATION.md](MIGRATION.md)

## ⚡ Início Rápido

```bash
# 1. Copiar configuração
cp .env.example .env

# 2. Editar .env com seus dados
# DISCORD_TOKEN=seu_token
# CHANNEL_ID_NOTICIAS=seu_id
# CHANNEL_ID_IOTD=outro_id

# 3. Instalar & executar
pip install -r requirements.txt
python run.py
```

Ou use os scripts:
```bash
# Windows
scripts/iniciar.bat

# Linux/Mac
./scripts/iniciar.sh
```

## 📚 Documentação

Toda a documentação está na pasta `docs/`:

- **[docs/QUICK_START.md](docs/QUICK_START.md)** - 5 passos para começar ⭐
- **[docs/README.md](docs/README.md)** - Documentação completa
- **[docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)** - Solução de problemas
- **[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)** - Como rodar 24/7
- **[docs/ADVANCED_CONFIG.md](docs/ADVANCED_CONFIG.md)** - Customizações
- **[docs/TIPS_AND_TRICKS.md](docs/TIPS_AND_TRICKS.md)** - Dicas & truques
- **[docs/CHANGELOG.md](docs/CHANGELOG.md)** - Histórico de versões
- **[MIGRATION.md](MIGRATION.md)** - Nova arquitetura (leia se atualizou!)

## 🏗️ Estrutura do Projeto

```
bot-noticias-space/
├── src/                    # Código-fonte
│   ├── bot.py             # Bot principal
│   ├── config.py          # Configurações
│   └── modules/           # Módulos (RSS, tradução, etc)
├── tests/                 # Testes
├── docs/                  # Documentação
├── scripts/               # Scripts (iniciar.bat, iniciar.sh)
├── run.py                 # Entry point (EXECUTE ESTE!)
└── ...
```

## ✨ Funcionalidades

- 📰 **5 Feeds RSS** - NASA, Space.com, Space Today Brasil, JPL
- ⏰ **Verificação a cada 1 hora** - Automática
- 🌐 **Tradução para português** - Sem API key!
- 🎨 **Embeds formatados** - Bonitos no Discord
- 🛡️ **Sem duplicatas** - Sistema inteligente de rastreamento
- 💻 **Código profissional** - Arquitetura escalável

## 🎯 Feeds Monitorados

1. NASA IOTD (Imagem do Dia)
2. NASA - Notícias Gerais
3. Space.com
4. Space Today Brasil
5. NASA JPL - Notícias

## 🤖 Comandos

```
!noticias   # Força verificação imediata
!status     # Status do bot
!ajuda      # Menu de ajuda
```

## 🔧 Requisitos

- Python 3.8+
- Token do Discord
- Conta/servidor Discord

## 📝 Notas Importantes

- A **documentação antiga na raiz foi removida**
- Todos os arquivos estão em **pastas organizadas**
- Use `python run.py` para executar
- Leia [MIGRATION.md](MIGRATION.md) se acabou de atualizar

## 🆘 Ajuda

1. Leia [docs/QUICK_START.md](docs/QUICK_START.md) para começar
2. Veja [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) para problemas
3. Confira [MIGRATION.md](MIGRATION.md) para a nova estrutura

## 📄 Licença

Projeto livre para uso pessoal e educacional.

---

**Versão:** 1.0.0 (Nova Arquitetura)  
**Status:** ✅ Pronto para uso  
**Data:** 02/03/2024

👉 **Comece em:** [docs/QUICK_START.md](docs/QUICK_START.md)
