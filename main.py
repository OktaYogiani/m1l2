import discord
from discord.ext import commands
import random
from config import TOKEN

intents = discord.Intents.default()
intents.message_content = True

client = commands.Bot(command_prefix='/', intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.command()
async def add(ctx, a: int, b: int):
    hasil = a + b
    await ctx.send(f"HASIL DARI {a} + {b} adalah {hasil}")

@client.command()
async def choose(ctx, *opsi):
    pilihan = random.choice(opsi)
    await ctx.send(f"Aku memilih: {pilihan}")

class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def info(self):
        return f"Mobil merek {self.brand} berwarna {self.color}"

@client.command()
async def car(ctx, brand, color):
    mobil = Car(brand, color)
    await ctx.send(mobil.info())

client.run(TOKEN)