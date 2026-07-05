import discord
from discord.ext import commands
import aiosqlite
from database import DB_PATH

class Antinuke(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_group(invoke_without_command=True)
    async def antinuke(self, ctx):
        await ctx.send("Use `antinuke enable/disable/whitelist`")

    @antinuke.command()
    @commands.has_permissions(administrator=True)
    async def enable(self, ctx):
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("INSERT OR REPLACE INTO antinuke (guild_id, enabled) VALUES (?, 1)", (ctx.guild.id,))
            await db.commit()
        await ctx.send("🛡️ Antinuke **enabled**")

    @antinuke.command()
    @commands.has_permissions(administrator=True)
    async def disable(self, ctx):
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("UPDATE antinuke SET enabled=0 WHERE guild_id=?", (ctx.guild.id,))
            await db.commit()
        await ctx.send("🛡️ Antinuke **disabled**")

    async def is_enabled(self, guild_id):
        async with aiosqlite.connect(DB_PATH) as db:
            cur = await db.execute("SELECT enabled FROM antinuke WHERE guild_id=?", (guild_id,))
            row = await cur.fetchone()
            return row and row[0] == 1

    @commands.Cog.listener()
    async def on_guild_channel_delete(self, channel):
        if not await self.is_enabled(channel.guild.id):
            return
        async for entry in channel.guild.audit_logs(limit=1, action=discord.AuditLogAction.channel_delete):
            if entry.user.id != channel.guild.owner_id:
                try:
                    await channel.guild.ban(entry.user, reason="Antinuke: Channel deletion")
                except:
                    pass

    @commands.Cog.listener()
    async def on_guild_role_delete(self, role):
        if not await self.is_enabled(role.guild.id):
            return
        async for entry in role.guild.audit_logs(limit=1, action=discord.AuditLogAction.role_delete):
            if entry.user.id != role.guild.owner_id:
                try:
                    await role.guild.ban(entry.user, reason="Antinuke: Role deletion")
                except:
                    pass

async def setup(bot):
    await bot.add_cog(Antinuke(bot))