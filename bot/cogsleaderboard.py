import discord
from discord.ext import commands
import aiosqlite
from database import DB_PATH
import random

class Leaderboard(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot or not message.guild:
            return
        xp_gain = random.randint(5, 15)
        async with aiosqlite.connect(DB_PATH) as db:
            cur = await db.execute("SELECT xp, level FROM levels WHERE guild_id=? AND user_id=?",
                                    (message.guild.id, message.author.id))
            row = await cur.fetchone()
            if row:
                xp, lvl = row[0]+xp_gain, row[1]
                if xp >= (lvl+1)*100:
                    lvl += 1
                    await message.channel.send(f"🎉 {message.author.mention} leveled up to **{lvl}**!")
                await db.execute("UPDATE levels SET xp=?, level=? WHERE guild_id=? AND user_id=?",
                                 (xp, lvl, message.guild.id, message.author.id))
            else:
                await db.execute("INSERT INTO levels VALUES (?, ?, ?, 0)",
                                 (message.guild.id, message.author.id, xp_gain))
            await db.commit()

    @commands.hybrid_command()
    async def rank(self, ctx, member: discord.Member = None):
        member = member or ctx.author
        async with aiosqlite.connect(DB_PATH) as db:
            cur = await db.execute("SELECT xp, level FROM levels WHERE guild_id=? AND user_id=?",
                                    (ctx.guild.id, member.id))
            row = await cur.fetchone()
        if not row:
            return await ctx.send("No rank yet!")
        embed = discord.Embed(title=f"{member.name}'s Rank", color=0x2b2d31)
        embed.add_field(name="Level", value=row[1])
        embed.add_field(name="XP", value=row[0])
        await ctx.send(embed=embed)

    @commands.hybrid_command()
    async def leaderboard(self, ctx):
        async with aiosqlite.connect(DB_PATH) as db:
            cur = await db.execute("SELECT user_id, xp, level FROM levels WHERE guild_id=? ORDER BY xp DESC LIMIT 10",
                                    (ctx.guild.id,))
            rows = await cur.fetchall()
        embed = discord.Embed(title="🏆 Leaderboard", color=0x2b2d31)
        desc = ""
        for i, (uid, xp, lvl) in enumerate(rows, 1):
            u = ctx.guild.get_member(uid)
            desc += f"`{i}.` {u.mention if u else uid} - Lvl {lvl} ({xp} XP)\n"
        embed.description = desc or "No data"
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Leaderboard(bot))