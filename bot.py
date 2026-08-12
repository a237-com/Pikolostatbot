import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚽ Bienvenue sur PIKOLO STAT !\n\n"
        "Je suis ton assistant de prédictions football.\n\n"
        "Commandes disponibles :\n"
        "/start - Démarrer le bot\n"
        "/help - Afficher l'aide\n"
        "/predict - Faire une prédiction"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 PIKOLO STAT\n\n"
        "Le système de prédiction sera progressivement connecté "
        "aux données des matchs.\n\n"
        "Utilise /predict pour tester le système."
    )


async def predict(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔎 PIKOLO STAT analyse actuellement les données...\n\n"
        "⚠️ Cette version est encore en développement.\n"
        "Les prédictions réelles seront ajoutées dans la prochaine étape."
    )


def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")

    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN n'est pas configuré.")

    application = Application.builder().token(token).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("predict", predict))

    print("PIKOLO STAT est démarré...")
    application.run_polling()


if __name__ == "__main__":
    main()
