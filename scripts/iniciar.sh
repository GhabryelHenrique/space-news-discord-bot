#!/bin/bash

# Script para iniciar o Bot de Notícias de Espaço no Linux/Mac

echo ""
echo "========================================"
echo "  Bot Discord - Noticias de Espaco"
echo "========================================"
echo ""

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "ERRO: Python 3 não encontrado!"
    echo "Por favor, instale Python 3.8+ usando:"
    echo "  Ubuntu/Debian: sudo apt-get install python3 python3-pip"
    echo "  macOS: brew install python3"
    exit 1
fi

# Verificar se arquivo .env existe
if [ ! -f ".env" ]; then
    echo "AVISO: Arquivo .env não encontrado!"
    echo "Criando .env a partir de .env.example..."
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo ".env criado! Edite o arquivo com seus dados:"
        echo "  - DISCORD_TOKEN"
        echo "  - CHANNEL_ID_NOTICIAS"
        echo "  - CHANNEL_ID_IOTD"
        echo ""
        read -p "Pressione ENTER para continuar..."
    else
        echo "ERRO: Arquivo .env.example não encontrado!"
        exit 1
    fi
fi

# Verificar e criar virtual environment se necessário
if [ ! -d "venv" ]; then
    echo "Criando ambiente virtual..."
    python3 -m venv venv
fi

# Ativar virtual environment
source venv/bin/activate

# Instalar/atualizar dependências
echo "Verificando dependencias..."
pip install -q -r requirements.txt

if [ $? -ne 0 ]; then
    echo "ERRO ao instalar dependencias!"
    exit 1
fi

# Iniciar o bot
echo ""
echo "Iniciando bot..."
echo ""
python3 run.py

# Se bot desconectar
echo ""
echo "Bot parou de executar"
read -p "Pressione ENTER para sair..."
