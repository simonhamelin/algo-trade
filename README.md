# Bot de Trading avec Signaux Telegram

Projet personnel (mai 2025) : un bot Telegram en Python qui lit le cours BTC/USDT sur Binance et envoie des signaux d'achat ou de vente selon la position du prix par rapport à sa moyenne mobile sur 20 périodes.

## Fonctionnalités

- Analyse technique basée sur la moyenne mobile simple (SMA 20) des bougies 1 h BTC/USDT
- Envoi des signaux via Telegram
- Vérification prévue toutes les heures
- Commandes Telegram pour interagir avec le bot

## Points techniques

- Bot asynchrone avec python-telegram-bot 20 (`asyncio`) : un handler par commande et une tâche de surveillance lancée avec `asyncio.create_task`.
- Données de marché via ccxt (`fetch_ohlcv`, 100 dernières bougies 1 h) mises en DataFrame pandas, SMA calculée par `rolling(20)`.
- Secrets hors du code : token Telegram, chat ID et clés d'exchange lus dans un fichier `.env` avec python-dotenv.
- Erreurs journalisées avec `logging` ; après une erreur, nouvelle tentative au bout de 60 s.

## Stack

Python 3.9+, python-telegram-bot, ccxt, pandas, python-dotenv.

```
algo-trade/
├── trading_bot.py     # classe TradingBot : données, signal, commandes Telegram
├── requirements.txt
└── README.md
```

## Prérequis

- Python 3.9+
- Un bot Telegram (créé via @BotFather)

## Installation

1. Clonez le repository :
```bash
git clone https://github.com/simonhamelin/algo-trade.git
cd algo-trade
```

2. Installez les dépendances :
```bash
pip install -r requirements.txt
```

3. Créez un fichier `.env` à la racine et remplissez vos informations :
```
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
TELEGRAM_CHAT_ID=your_chat_id
EXCHANGE_API_KEY=your_exchange_api_key
EXCHANGE_API_SECRET=your_exchange_api_secret
```

Les clés d'exchange sont facultatives : le bot ne lit que des données publiques.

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
- `/status` - Affiche le dernier prix BTC/USDT
- `/help` - Affiche l'aide

## Stratégie de Trading

Le bot utilise une stratégie simple basée sur la moyenne mobile simple (SMA) :
- Signal d'achat : Prix > SMA20
- Signal de vente : Prix < SMA20

## Limite connue

En l'état, `run()` arrête l'application juste après l'avoir démarrée : le message de démarrage part, mais la vérification horaire et les commandes ne restent pas actives.

## Avertissement

Ce bot est fourni à titre éducatif uniquement. Ne l'utilisez pas pour du trading réel sans comprendre les risques associés au trading de cryptomonnaies.

## Développeur
[Simon Hamelin](https://github.com/simonhamelin)
