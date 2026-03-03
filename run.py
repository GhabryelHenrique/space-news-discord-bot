#!/usr/bin/env python3
"""
Entry Point do Bot Discord de Notícias de Espaço

Execute este arquivo para iniciar o bot:
    python run.py
"""

import sys
import os
from pathlib import Path

# Importar e executar o bot
from src.bot import bot, main

if __name__ == "__main__":
    import asyncio
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Bot encerrado!")
        sys.exit(0)
