import discord
from discord.ext import commands
import aiosqlite
from database import DB_PATH

class VoiceMaster(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.temp_channels = set()

    @commands.hybrid_command()
    @commands.has_permissions(administrator=True)
    async def vmsetup(self, ctx, channel: discord.VoiceChannel):
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("INSERT OR REPLACE INTO voicemaster VALUES (?, ?, ?)",
                             (ctx.guild.id, channel.id, channel.category.id if channel.category else None))
            await db.commit()
        await ctx.send(f"✅ VoiceMaster set to {channel.mention}")

    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):
        async with aiosqlite.connect(DB_PATH) as db:
            cur = await db.execute("SELECT join_channel_id, category_id FROM voicemaster WHERE guild_id=?", (member.guild.id,))
            row = await cur.fetchone()
        if not row:
            return
        join_id, cat_id = row
        if after.channel and after.channel.id == join_id:
            category = member.guild.get_channel(cat_id)
            ch = await member.guild.create_voice_channel(f"{member.name}'s Channel", category=category)
            await member.move_to(ch)
            self.temp_channels.add(ch.id)
        if before.channel and before.channel.id in self.temp_channels and len(before.channel.members) == 0:
            try:
                await before.channel.delete()
                self.temp_channels.discard(before.channel.id)
            except: pass

async def setup(bot):
    await bot.add_cog(VoiceMaster(bot))