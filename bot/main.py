import discord
from discord.ext import commands
import asyncio
import os
from dotenv import load_dotenv
from database import init_db

load_dotenv()

# Config values
TOKEN = os.getenv("TOKEN")
PREFIX = os.getenv("PREFIX", "?")

intents = discord.Intents.all()

class MyBot(commands.Bot):
    def __init__(self):
        super().__init__(
            command_prefix=commands.when_mentioned_or(PREFIX),
            intents=intents,
            help_command=None
        )

    async def setup_hook(self):
        await init_db()
        for filename in os.listdir("./cogs"):
            if filename.endswith(".py"):
                try:
                    await self.load_extension(f"cogs.{filename[:-3]}")
                    print(f"✅ Loaded {filename}")
                except Exception as e:
                    print(f"❌ Failed to load {filename}: {e}")

    async def on_ready(self):
        print(f"Logged in as {self.user}")
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name=f"{len(self.guilds)} servers | {PREFIX}help"
            )
        )

bot = MyBot()
bot.run(TOKEN)