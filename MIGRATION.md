# 📁 Guia de Migração - Nova Arquitetura do Projeto

## O Que Mudou?

O projeto foi reorganizado seguindo uma arquitetura profissional e escalável. Todos os arquivos foram movidos para pastas apropriadas.

## 🏗️ Nova Estrutura

```
bot-noticias-space/
│
├── 📂 src/                          # Código-fonte
│   ├── __init__.py
│   ├── bot.py                       # Bot principal (antigo main.py)
│   ├── config.py                    # Configurações
│   └── 📂 modules/                  # Módulos do bot
│       ├── __init__.py
│       ├── rss_fetcher.py
│       ├── translator.py
│       └── sent_tracker.py
│
├── 📂 tests/                        # Testes
│   ├── __init__.py
│   └── test_components.py
│
├── 📂 docs/                         # Documentação
│   ├── README.md
│   ├── QUICK_START.md
│   ├── TROUBLESHOOTING.md
│   ├── DEPLOYMENT.md
│   ├── ADVANCED_CONFIG.md
│   ├── TIPS_AND_TRICKS.md
│   ├── CHANGELOG.md
│   ├── PROJECT_SUMMARY.md
│   ├── INDEX.md
│   ├── START_HERE.txt
│   └── ESTRUTURA.txt
│
├── 📂 scripts/                      # Scripts de execução
│   ├── iniciar.bat                  # Windows
│   └── iniciar.sh                   # Linux/Mac
│
├── 🚀 run.py                        # Entry point (EXECUTE ESTE!)
├── .env.example                     # Exemplo de config
├── .env                             # Suas configurações
├── requirements.txt                 # Dependências
├── .gitignore                       # Configuração git
└── MIGRATION.md                     # Este arquivo
```

## 🔄 Como Executar o Bot

Existem 3 formas de executar:

### Forma 1: Arquivo de script (mais fácil)
```bash
# Windows
iniciar.bat

# Linux/Mac
./scripts/iniciar.sh
```

### Forma 2: Arquivo run.py direto
```bash
python run.py
```

### Forma 3: Importar do src
```python
from src.bot import bot, main

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
```

## 📚 Documentação

Toda a documentação foi movida para a pasta `docs/`. Para ler:

```bash
# Windows - abra em qualquer editor ou navegador
docs/README.md
docs/QUICK_START.md

# Linux/Mac
less docs/README.md
cat docs/QUICK_START.md
```

## 📝 Atualizações nos Imports

Se você customizou o código, atualize os imports assim:

### Antes (estrutura antiga)
```python
import config
from rss_fetcher import RSSFetcher
from translator import Translator
from sent_tracker import SentItemsTracker
```

### Depois (nova estrutura)
```python
from src.config import (
    RSS_FEEDS, CHECK_INTERVAL, ENABLE_TRANSLATION, TARGET_LANGUAGE
)
from src.modules import RSSFetcher, Translator, SentItemsTracker
```

Ou se estiver dentro da pasta `src/`:
```python
from config import RSS_FEEDS
from modules import RSSFetcher, Translator, SentItemsTracker
```

## ✅ Benefícios da Nova Estrutura

✅ **Organização profissional** - Código, testes e docs separados
✅ **Escalabilidade** - Fácil adicionar novos módulos
✅ **Mantenibilidade** - Estrutura clara e intuitiva
✅ **Testes** - Pasta dedicada para testes
✅ **Documentação** - Organizada em uma pasta
✅ **Scripts** - Separados em pasta própria
✅ **Entry point único** - `run.py` na raiz

## 🔗 Arquivos Movidos

| Arquivo Antigo | Local Novo | Tipo |
|---|---|---|
| main.py | src/bot.py | Código |
| config.py | src/config.py | Código |
| rss_fetcher.py | src/modules/rss_fetcher.py | Código |
| translator.py | src/modules/translator.py | Código |
| sent_tracker.py | src/modules/sent_tracker.py | Código |
| test_components.py | tests/test_components.py | Teste |
| iniciar.bat | scripts/iniciar.bat | Script |
| iniciar.sh | scripts/iniciar.sh | Script |
| README.md | docs/README.md | Docs |
| QUICK_START.md | docs/QUICK_START.md | Docs |
| ... | docs/ | Docs |

## 🚀 Próximos Passos

1. **Leia a documentação:**
   ```bash
   cat docs/QUICK_START.md
   ```

2. **Configure seu bot:**
   ```bash
   cp .env.example .env
   # Edite .env com seus dados
   ```

3. **Instale dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute o bot:**
   ```bash
   python run.py
   ```

## 🆘 Problemas Comuns

### "ModuleNotFoundError: No module named 'src'"
**Solução:** Execute de `run.py` na raiz:
```bash
python run.py
```

Não execute diretamente os arquivos em `src/`:
```bash
# ❌ ERRADO
python src/bot.py

# ✅ CORRETO
python run.py
```

### "Cannot find config"
**Solução:** O `run.py` já adiciona o path correto. Use:
```bash
python run.py
```

### Imports customizados
Se você criou scripts customizados, atualize assim:
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from bot import bot, main
from modules import RSSFetcher, Translator
```

## 📖 Referências de Estrutura

Está usando um projeto baseado em:
- [Python Project Layout](https://guido-lang.org/blog/python-intro.html)
- [Kenneth Reitz's Python Project Template](https://github.com/kennethreitz/samplemod)
- [Best Practices for Python Projects](https://docs.python-guide.org/writing/structure/)

## 🎓 Estrutura Final

```
bot-noticias-space/
├── src/
│   ├── __init__.py
│   ├── bot.py
│   ├── config.py
│   └── modules/
│       ├── __init__.py
│       ├── rss_fetcher.py
│       ├── translator.py
│       └── sent_tracker.py
├── tests/
│   ├── __init__.py
│   └── test_components.py
├── docs/
│   ├── README.md
│   ├── QUICK_START.md
│   ├── TROUBLESHOOTING.md
│   ├── DEPLOYMENT.md
│   ├── ADVANCED_CONFIG.md
│   ├── TIPS_AND_TRICKS.md
│   ├── CHANGELOG.md
│   ├── PROJECT_SUMMARY.md
│   ├── INDEX.md
│   ├── START_HERE.txt
│   └── ESTRUTURA.txt
├── scripts/
│   ├── iniciar.bat
│   └── iniciar.sh
├── run.py
├── .env.example
├── .env
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
└── MIGRATION.md
```

## ✨ Bom trabalho! 🚀

Seu projeto agora está organizado profissionalmente!

---

**Data:** 02/03/2024
**Versão:** 1.0.0 (com nova arquitetura)
**Status:** ✅ Pronto para uso
