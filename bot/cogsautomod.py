import discord
from discord.ext import commands
import re

INVITE_RE = re.compile(r"(discord\.gg|discord\.com/invite)/\w+", re.I)
LINK_RE = re.compile(r"https?://\S+")

class AutoMod(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot or not message.guild:
            return
        if message.author.guild_permissions.manage_messages:
            return
        if INVITE_RE.search(message.content):
            try:
                await message.delete()
                await message.channel.send(f"{message.author.mention} No invites!", delete_after=5)
            except: pass

async def setup(bot):
    await bot.add_cog(AutoMod(bot))