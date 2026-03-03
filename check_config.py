#!/usr/bin/env python3
"""
Verificar configuração
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / 'src'))

from config import ENABLE_TRANSLATION, TARGET_LANGUAGE

print(f"ENABLE_TRANSLATION: {ENABLE_TRANSLATION} (tipo: {type(ENABLE_TRANSLATION)})")
print(f"TARGET_LANGUAGE: {TARGET_LANGUAGE}")
