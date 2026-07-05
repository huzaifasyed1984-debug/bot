import discord
from discord.ext import commands
import aiosqlite
from database import DB_PATH

class Welcomer(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command()
    @commands.has_permissions(administrator=True)
    async def welcomeset(self, ctx, channel: discord.TextChannel, *, message: str):
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("INSERT OR REPLACE INTO welcomer VALUES (?, ?, ?)", (ctx.guild.id, channel.id, message))
            await db.commit()
        await ctx.send(f"✅ Welcome channel set to {channel.mention}")

    @commands.Cog.listener()
    async def on_member_join(self, member):
        async with aiosqlite.connect(DB_PATH) as db:
            cur = await db.execute("SELECT channel_id, message FROM welcomer WHERE guild_id=?", (member.guild.id,))
            row = await cur.fetchone()
        if not row:
            return
        ch = member.guild.get_channel(row[0])
        if ch:
            msg = row[1].replace("{user}", member.mention).replace("{server}", member.guild.name)
            await ch.send(msg)

async def setup(bot):
    await bot.add_cog(Welcomer(bot))