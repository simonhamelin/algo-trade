# Bot de Trading avec Signaux Telegram

Ce bot de trading analyse le marché des cryptomonnaies et envoie des signaux d'achat/vente via Telegram.

## Fonctionnalités

- Analyse technique basée sur la moyenne mobile simple (SMA)
- Envoi de signaux via Telegram
- Surveillance continue du marché
- Commandes Telegram pour interagir avec le bot

## Prérequis

- Python 3.8+
- Un compte sur un exchange de cryptomonnaies (par défaut: Binance)
- Un bot Telegram (créé via @BotFather)

## Installation

1. Clonez le repository :
```bash
git clone [url-du-repo]
cd algo-trade
```

2. Installez les dépendances :
```bash
pip install -r requirements.txt
```

3. Créez un fichier `.env` à partir du modèle `.env.example` et remplissez vos informations :
```
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
TELEGRAM_CHAT_ID=your_chat_id
EXCHANGE_API_KEY=your_exchange_api_key
EXCHANGE_API_SECRET=your_exchange_api_secret
```

## Configuration du Bot Telegram

1. Créez un nouveau bot Telegram via @BotFather
2. Copiez le token fourni dans votre fichier `.env`
3. Démarrez une conversation avec votre bot
4. Obtenez votre CHAT_ID en envoyant un message à @userinfobot

## Utilisation

Lancez le bot :
```bash
python trading_bot.py
```

### Commandes Telegram disponibles

- `/start` - Démarre le bot
- `/status` - Affiche le statut actuel du marché
- `/help` - Affiche l'aide

## Stratégie de Trading

Le bot utilise une stratégie simple basée sur la moyenne mobile simple (SMA) :
- Signal d'achat : Prix > SMA20
- Signal de vente : Prix < SMA20

## Avertissement

Ce bot est fourni à titre éducatif uniquement. Ne l'utilisez pas pour du trading réel sans comprendre les risques associés au trading de cryptomonnaies. 

## Developpeur
[Simon Hamelin](https://github.com/simonhamel1)
