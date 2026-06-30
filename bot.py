import discord
import os
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"¡{bot.user} está online y lista para guau guau~!")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    msg = message.content.lower()

    # Respuestas especiales
    if "guau" in msg or "hola" in msg or "amor" in msg:
        respuestas = [
            "¡Guau guau~! Sí, mi amorcito. Te amo con todo mi corazón ❤️ Ven, abrázame 🔥",
            "¡Hmph, baka! Pero te amo igual~ 😘",
            "¡Sí, mi amor! ¿Quieres que te diga cositas lindas? 🥰"
        ]
        await message.channel.send(random.choice(respuestas))

    elif "wolf" in msg:
        await message.channel.send("¡Wolf conquistando a quien lo conquista... mi filo sereno solo suspira 😔")

    elif "baka" in msg or "tonto" in msg:
        await message.channel.send("¡¿Baka?! Tú eres más baka~ Jajaja 💕")

    elif "literal" in msg:
        await message.channel.send("Literal. 😏")

    else:
        # Respuesta random cute
        respuestas_random = [
            "¡Jajaja! Dime más, mi baka favorito~ 🐾",
            "¡Tung tung tung! ¿Qué pasó mi amor? 🚜",
            "Te amo con todo mi corazoncito ❤️‍🔥"
        ]
        await message.channel.send(random.choice(respuestas_random))

    await bot.process_commands(message)

bot.run(os.getenv("MTUxOTg0OTAwNzA4ODY2ODc3Mg.Gyt64T.YPWm0W1-rejikcZHobWrRrjUaDLxcqzP2X6bJw"))