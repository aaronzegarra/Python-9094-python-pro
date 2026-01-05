import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print('Ha iniciado sesión como ' + str(bot.user))

memes = {
    "animales": [
        ("https://link-meme-perro1", 6),   # común
        ("https://link-meme-gato1", 6),    # común
        ("https://link-meme-capybara", 2), # raro
        ("https://link-meme-pandaLegend", 1) # legendario
    ],
    "escuela": [
        ("https://link-meme-tarea1", 6),
        ("https://link-meme-examen1", 4),
        ("https://link-meme-profeLegend", 1)
    ],
}

def elegir_meme(categoria):
    items = memes.get(categoria, [])
    if not items:
        return None
    links = [x[0] for x in items]
    pesos = [x[1] for x in items]
    return random.choices(links, weights=pesos, k=1)[0]

@bot.command()
async def animales(ctx):
    meme = elegir_meme("animales")
    await ctx.send(meme if meme else "No hay memes en esa categoría.")

@bot.command()
async def escuela(ctx):
    meme = elegir_meme("escuela")
    await ctx.send(meme if meme else "No hay memes en esa categoría.")

@bot.command()
async def meme(ctx, categoria=None):
    if categoria is None:
        categoria = random.choice(list(memes.keys()))
    meme = elegir_meme(categoria)
    if meme is None:
        await ctx.send("Categorías: " + ", ".join(memes.keys()))
    else:
        await ctx.send(meme)

bot.run("TU_TOKEN_AQUI")
