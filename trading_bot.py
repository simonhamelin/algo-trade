import os
import logging
from datetime import datetime
import ccxt
import pandas as pd
from dotenv import load_dotenv
from telegram.ext import Application, CommandHandler
import asyncio

# Configuration du logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Chargement des variables d'environnement
load_dotenv()

class TradingBot:
    def __init__(self):
        # Configuration Telegram
        self.telegram_token = os.getenv('TELEGRAM_BOT_TOKEN')
        self.chat_id = os.getenv('TELEGRAM_CHAT_ID', '123456789')  # CHAT_ID de test par défaut
        
        # Configuration de l'exchange (par défaut Binance)
        self.exchange = ccxt.binance({
            'apiKey': os.getenv('EXCHANGE_API_KEY'),
            'secret': os.getenv('EXCHANGE_API_SECRET'),
            'enableRateLimit': True
        })

    async def send_telegram_message(self, message):
        """Envoie un message via Telegram."""
        try:
            await self.bot_app.bot.send_message(chat_id=self.chat_id, text=message)
            logger.info(f"Message envoyé: {message}")
        except Exception as e:
            logger.error(f"Erreur lors de l'envoi du message: {e}")

    def get_market_data(self, symbol='BTC/USDT', timeframe='1h', limit=100):
        """Récupère les données du marché."""
        try:
            ohlcv = self.exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
            df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            return df
        except Exception as e:
            logger.error(f"Erreur lors de la récupération des données: {e}")
            return None

    def analyze_market(self, df):
        """Analyse le marché et génère des signaux."""
        if df is None or len(df) < 20:
            return None

        # Calcul de la moyenne mobile simple sur 20 périodes
        df['SMA20'] = df['close'].rolling(window=20).mean()
        
        # Génération des signaux
        last_close = df['close'].iloc[-1]
        last_sma = df['SMA20'].iloc[-1]
        
        if last_close > last_sma:
            return f"SIGNAL ACHAT 📈\nPrix: {last_close}\nSMA20: {last_sma:.2f}"
        elif last_close < last_sma:
            return f"SIGNAL VENTE 📉\nPrix: {last_close}\nSMA20: {last_sma:.2f}"
        return None

    async def check_signals(self):
        """Vérifie les signaux de trading périodiquement."""
        while True:
            try:
                df = self.get_market_data()
                signal = self.analyze_market(df)
                
                if signal:
                    await self.send_telegram_message(signal)
                
                await asyncio.sleep(3600)  # Vérifie toutes les heures
            except Exception as e:
                logger.error(f"Erreur lors de la vérification des signaux: {e}")
                await asyncio.sleep(60)

    async def start_command(self, update, context):
        """Gère la commande /start."""
        welcome_message = """
🤖 Bot de Trading démarré!
Commandes disponibles:
/status - Voir le statut actuel du marché
/help - Afficher l'aide
        """
        await update.message.reply_text(welcome_message)

    async def status_command(self, update, context):
        """Gère la commande /status."""
        df = self.get_market_data()
        if df is not None:
            last_price = df['close'].iloc[-1]
            message = f"Prix actuel BTC/USDT: {last_price:.2f} USDT"
            await update.message.reply_text(message)
        else:
            await update.message.reply_text("Impossible d'obtenir le statut actuel.")

    async def help_command(self, update, context):
        """Gère la commande /help."""
        help_message = """
📈 Bot de Trading - Aide
Commandes:
/start - Démarrer le bot
/status - Voir le statut actuel du marché
/help - Afficher ce message d'aide
        """
        await update.message.reply_text(help_message)

    async def run(self):
        """Démarre le bot."""
        # Initialisation du bot Telegram
        self.bot_app = Application.builder().token(self.telegram_token).build()
        
        # Ajout des handlers pour les commandes
        self.bot_app.add_handler(CommandHandler("start", self.start_command))
        self.bot_app.add_handler(CommandHandler("status", self.status_command))
        self.bot_app.add_handler(CommandHandler("help", self.help_command))
        
        # Démarrage des tâches asynchrones
        try:
            async with self.bot_app:
                await self.bot_app.initialize()
                await self.bot_app.start()
                await self.bot_app.updater.start_polling()
                
                # Envoi d'un message de démarrage
                await self.send_telegram_message("🤖 Bot de trading démarré et en ligne!")
                
                # Démarre la vérification des signaux dans une tâche séparée
                signal_task = asyncio.create_task(self.check_signals())
                
                # Garde le bot actif
                await self.bot_app.updater.stop()
                await self.bot_app.stop()
                await self.bot_app.shutdown()
                
                # Annule la tâche de vérification des signaux
                signal_task.cancel()
                try:
                    await signal_task
                except asyncio.CancelledError:
                    pass
        except Exception as e:
            logger.error(f"Erreur lors de l'exécution du bot: {e}")

if __name__ == "__main__":
    bot = TradingBot()
    asyncio.run(bot.run())