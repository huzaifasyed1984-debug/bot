import discord
from discord.ext import commands
import random

class Fun(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command()
    async def roll(self, ctx, sides: int = 6):
        await ctx.send(f"🎲 You rolled a **{random.randint(1, sides)}**")

    @commands.hybrid_command()
    async def coinflip(self, ctx):
        await ctx.send(f"🪙 **{random.choice(['Heads', 'Tails'])}**")

    @commands.hybrid_command(name="8ball")
    async def eightball(self, ctx, *, question: str):
        responses = ["Yes", "No", "Maybe", "Ask again later", "Definitely", "Never"]
        await ctx.send(f"🎱 {random.choice(responses)}")

async def setup(bot):
    await bot.add_cog(Fun(bot))