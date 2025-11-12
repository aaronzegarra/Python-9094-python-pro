import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Ha iniciado sesión como {bot.user}')

consejos = [
    "Apaga las luces cuando no las necesites.",
    "Reduce, reutiliza y recicla siempre que puedas.",
    "Lleva una botella reutilizable en lugar de comprar botellas de plástico.",
    "Evita el plástico de un solo uso cuando tengas alternativas.",
    "Usa transporte público, camina o usa bicicleta cuando sea posible.",
    "No desperdicies agua al ducharte o lavarte los dientes.",
    "Planta un árbol o cuida plantas en casa.",
    "Compra solo lo que realmente necesites para evitar desperdicio.",
    "Separa correctamente tus residuos en orgánicos, reciclables y no reciclables.",
    "Comparte buenos hábitos ambientales con tus amigos y familia."
]

@bot.command()
async def consejo(ctx):
    tip = random.choice(consejos)
    await ctx.send(tip)

bot.run("ña")
