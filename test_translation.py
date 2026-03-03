#!/usr/bin/env python3
"""
Script para testar servidores de tradução
"""
import asyncio
import aiohttp
import sys

async def test_servers():
    print("🧪 Testando APIs de Tradução\n")
    
    # Teste LibreTranslate
    print("1️⃣  Testando LibreTranslate...")
    try:
        payload = {
            "q": "Hello world",
            "source": "auto",
            "target": "pt"
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                "https://libre.de/api/translate",
                json=payload,
                timeout=aiohttp.ClientTimeout(total=10),
                ssl=False
            ) as response:
                print(f"   Status: {response.status}")
                content_type = response.headers.get('content-type', '')
                print(f"   Content-Type: {content_type}")
                
                if response.status == 200 and 'application/json' in content_type:
                    try:
                        data = await response.json()
                        print(f"   ✅ LibreTranslate funciona!")
                        print(f"   Tradução: {data.get('translatedText', 'N/A')}")
                    except Exception as e:
                        print(f"   ❌ Erro ao parsear JSON: {e}")
                else:
                    print(f"   ❌ Resposta inválida")
                        
    except Exception as e:
        print(f"   ❌ Erro: {type(e).__name__}: {e}")
    
    # Teste MyMemory
    print("\n2️⃣  Testando MyMemory API...")
    try:
        params = {
            "q": "Hello world",
            "langpair": "en|pt"
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.get(
                "https://api.mymemory.translated.net/get",
                params=params,
                timeout=aiohttp.ClientTimeout(total=10),
                ssl=False
            ) as response:
                print(f"   Status: {response.status}")
                
                if response.status == 200:
                    try:
                        data = await response.json()
                        if data.get('responseStatus') == 200:
                            translated = data.get('responseData', {}).get('translatedText', '')
                            print(f"   ✅ MyMemory funciona!")
                            print(f"   Tradução: {translated}")
                        else:
                            print(f"   ❌ Status: {data.get('responseStatus')}")
                    except Exception as e:
                        print(f"   ❌ Erro: {e}")
                else:
                    print(f"   ❌ Status inválido: {response.status}")
                        
    except Exception as e:
        print(f"   ❌ Erro: {type(e).__name__}: {e}")

if __name__ == "__main__":
    asyncio.run(test_servers())
