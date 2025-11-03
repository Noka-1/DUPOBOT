import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

# Wczytanie zmiennych środowiskowych z pliku .env
load_dotenv()

# Token z pliku .env
token = os.getenv("TOKEN")

# Konfiguracja loggera
logging.basicConfig(
    level=logging.DEBUG,  # poziom logów
    handlers=[logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')],
    format='[%(asctime)s] [%(levelname)s] %(name)s: %(message)s'
)

# Ustawienie intentów (uprawnień bota)
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# Inicjalizacja bota
bot = commands.Bot(command_prefix=';', intents=intents)

# Event uruchamiany po zalogowaniu bota
@bot.event
async def on_ready():
    print(f"✅ Zalogowano jako {bot.user.name}")

    # 🏓 Komenda ping
    @bot.command()
    async def ping(ctx):
        await ctx.send("🏓 Pong!")

    # 👋 Komenda powitania
    @bot.command()
    async def hello(ctx):
        await ctx.send(f"Cześć {ctx.author.mention}! 👋")

    # 💡 Komenda z informacjami o bocie
    @bot.command()
    async def info(ctx):
        embed = discord.Embed(
            title="🤖 Informacje o bocie",
            description="To jest bot stworzony w Pythonie przy użyciu py-cord!",
            color=discord.Color.blurple()
        )
        embed.add_field(name="Autor", value="Twój nick 😎", inline=False)
        embed.add_field(name="Prefix", value="`;`", inline=False)
        await ctx.send(embed=embed)

# 🧹 Usuwanie wiadomości
@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int = 5):
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"🧹 Usunięto {amount} wiadomości!", delete_after=3)

# 🚪 Wyrzucanie użytkownika
@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason=None):
    await member.kick(reason=reason)
    await ctx.send(f"👢 Wyrzucono {member.name} z serwera.")

# 🔨 Banowanie użytkownika
@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason=None):
    await member.ban(reason=reason)
    await ctx.send(f"🔨 Zbanowano {member.name}.")


# Uruchomienie bota
bot.run(token)


