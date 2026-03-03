@echo off
REM Script para iniciar o Bot de Notícias de Espaço no Windows

echo.
echo ========================================
echo   Bot Discord - Noticias de Espaco
echo ========================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERRO: Python não encontrado!
    echo Por favor, instale Python 3.8+ de https://www.python.org
    echo Certifique-se de marcar "Add Python to PATH" durante a instalacao
    pause
    exit /b 1
)

REM Verificar se arquivo .env existe
if not exist ".env" (
    echo AVISO: Arquivo .env não encontrado!
    echo Criando .env a partir de .env.example...
    if exist ".env.example" (
        copy .env.example .env
        echo .env criado! Edite o arquivo com seus dados:
        echo - DISCORD_TOKEN
        echo - CHANNEL_ID_NOTICIAS
        echo - CHANNEL_ID_IOTD
        echo.
        pause
    ) else (
        echo ERRO: Arquivo .env.example não encontrado!
        pause
        exit /b 1
    )
)

REM Instalar dependências se necessário
echo Verificando dependencias...
pip list | findstr discord.py >nul
if errorlevel 1 (
    echo Instalando dependencias...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERRO ao instalar dependencias!
        pause
        exit /b 1
    )
)

REM Iniciar o bot
echo.
echo Iniciando bot...
echo.
python run.py

REM Se bot desconectar
echo.
echo Bot parou de executar
pause
