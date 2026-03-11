import discord
from discord.ext import commands
import requests

TOKEN = "..."

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")

# buscar pokemon por numero o nombre
@bot.command()
async def pokemon(ctx, nombre):
    
    url = f"https://pokeapi.co/api/v2/pokemon/{nombre.lower()}"
    r = requests.get(url)

    if r.status_code != 200:
        await ctx.send("Pokemon no encontrado.")
        return

    data = r.json()

    nombre = data["name"]
    numero = data["id"]
    tipos = [t["type"]["name"] for t in data["types"]]

    mensaje = f"""
Numero: {numero}
Nombre: {nombre}
Tipo: {', '.join(tipos)}
"""

    await ctx.send(mensaje)

# buscar pokemon por tipo
@bot.command()
async def tipo(ctx, tipo):

    url = f"https://pokeapi.co/api/v2/type/{tipo.lower()}"
    r = requests.get(url)

    if r.status_code != 200:
        await ctx.send("Tipo no encontrado.")
        return

    data = r.json()

    lista = []
    for p in data["pokemon"][:20]:
        lista.append(p["pokemon"]["name"])

    await ctx.send(f"Pokemon tipo {tipo}:\n" + ", ".join(lista))

bot.run("TOKEN")
