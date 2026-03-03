#!/usr/bin/env python3
"""
Teste de tradução
"""
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / 'src'))

from modules.translator import Translator

async def test():
    text = "NASA Adds Mission to Artemis Lunar Program"
    print(f"Texto original: {text}\n")
    
    translator = Translator()
    result = await translator.translate_text(text, 'pt-BR')
    
    print(f"Tradução: {result}")
    
    if result != text:
        print("✅ Tradução funcionou!")
    else:
        print("❌ Tradução não funcionou")

asyncio.run(test())
