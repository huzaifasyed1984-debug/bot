import discord
from discord.ext import commands
import config

# Module list with emojis (exactly like Zynrax)
MODULES = {
    "Antinuke": {"emoji": "🛡️", "desc": "Protect your server from nukes"},
    "AutoMod": {"emoji": "🔤", "desc": "Auto moderation system"},
    "Automations": {"emoji": "🔗", "desc": "Automate server tasks"},
    "Autoresponder": {"emoji": "❤️", "desc": "Custom auto responses"},
    "CustomRole": {"emoji": "🎭", "desc": "Create custom roles"},
    "Fun": {"emoji": "🎉", "desc": "Fun commands to enjoy"},
    "General": {"emoji": "🔔", "desc": "General bot commands"},
    "Giveaway": {"emoji": "🎁", "desc": "Host giveaways"},
    "Leaderboard": {"emoji": "🏆", "desc": "Server leaderboard system"},
    "Logging": {"emoji": "📝", "desc": "Log server events"},
    "Moderation": {"emoji": "🔨", "desc": "Moderation commands"},
    "Music": {"emoji": "🎵", "desc": "Play music in voice channels"},
    "Permit": {"emoji": "✅", "desc": "Permission management"},
    "Pfp": {"emoji": "🖼️", "desc": "Profile picture commands"},
    "ReactionRoles": {"emoji": "🔥", "desc": "Reaction based roles"},
    "Ticket": {"emoji": "🎫", "desc": "Support ticket system"},
    "Utility": {"emoji": "⚙️", "desc": "Useful utility commands"},
    "Voice": {"emoji": "🎤", "desc": "Voice channel commands"},
    "VoiceMaster": {"emoji": "🎙️", "desc": "Temporary voice channels"},
    "Welcomer": {"emoji": "👋", "desc": "Welcome new members"},
}


class HelpDropdown(discord.ui.Select):
    def __init__(self, bot, author_id):
        self.bot = bot
        self.author_id = author_id
        
        options = [
            discord.SelectOption(
                label=name,
                emoji=data["emoji"],
                description=data["desc"][:100]
            )
            for name, data in MODULES.items()
        ]
        
        super().__init__(
            placeholder="Select Module From Here",
            min_values=1,
            max_values=1,
            options=options,
            custom_id="help_dropdown"
        )

    async def callback(self, interaction: discord.Interaction):
        # Only original user can use it
        if interaction.user.id != self.author_id:
            return await interaction.response.send_message(
                "❌ This is not for you! Run `?help` yourself.",
                ephemeral=True
            )
        
        module = self.values[0]
        cog = self.bot.get_cog(module)
        
        embed = discord.Embed(
            title=f"{MODULES[module]['emoji']} {module} Module",
            description=f"*{MODULES[module]['desc']}*",
            color=config.EMBED_COLOR
        )
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        
        if cog:
            cmds = cog.get_commands()
            if cmds:
                cmd_list = []
                for cmd in cmds:
                    cmd_list.append(f"`{cmd.name}`")
                embed.add_field(
                    name=f"📌 Commands ({len(cmds)})",
                    value=" • ".join(cmd_list),
                    inline=False
                )
                embed.add_field(
                    name="💡 Usage",
                    value=f"Type `{config.PREFIX}<command>` to use a command\nExample: `{config.PREFIX}{cmds[0].name}`",
                    inline=False
                )
            else:
                embed.description = "⚠️ No commands available in this module yet."
        else:
            embed.description = "⚠️ This module is not loaded yet."
        
        embed.set_footer(
            text=f"Requested by {interaction.user}",
            icon_url=interaction.user.display_avatar.url
        )
        
        await interaction.response.edit_message(embed=embed, view=self.view)


class HelpView(discord.ui.View):
    def __init__(self, bot, author_id):
        super().__init__(timeout=180)
        self.bot = bot
        self.author_id = author_id
        self.add_item(HelpDropdown(bot, author_id))
        
        # Add link buttons
        self.add_item(discord.ui.Button(
            label="Invite Me",
            style=discord.ButtonStyle.link,
            url=config.INVITE_URL,
            emoji="🔗"
        ))
        self.add_item(discord.ui.Button(
            label="Support",
            style=discord.ButtonStyle.link,
            url=config.SUPPORT_SERVER,
            emoji="💬"
        ))

    async def on_timeout(self):
        for item in self.children:
            if isinstance(item, discord.ui.Select):
                item.disabled = True
        try:
            await self.message.edit(view=self)
        except:
            pass


class General(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command(name="help", description="Show the help menu")
    async def help(self, ctx):
        total_cmds = len(set(self.bot.walk_commands()))
        
        # Build module list text
        module_text = "\n".join([
            f"{data['emoji']} » **{name}**"
            for name, data in MODULES.items()
        ])
        
        embed = discord.Embed(
            color=config.EMBED_COLOR,
            description=(
                f"# Hey, I'm {self.bot.user.name}™\n"
                f"A powerful multipurpose bot with **Fastest Antinuke**\n\n"
                f"• **My Prefix is** `{config.PREFIX}`\n"
                f"• **Total Commands:** `{total_cmds}`\n"
                f"• **Choose a Specific Module of your Desire**\n\n"
                f"{module_text}\n\n"
                f"🔗 **Links**\n"
                f"[Invite Me]({config.INVITE_URL}) | "
                f"[Support Server]({config.SUPPORT_SERVER})"
            )
        )
        
        # Bot's PFP as thumbnail (top right like Zynrax)
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        
        embed.set_footer(
            text=f"Powered By {self.bot.user.name} Development™ | Designed By You"
        )
        
        view = HelpView(self.bot, ctx.author.id)
        message = await ctx.send(embed=embed, view=view)
        view.message = message

    @commands.hybrid_command(name="ping", description="Check bot latency")
    async def ping(self, ctx):
        embed = discord.Embed(
            title="🏓 Pong!",
            description=f"**Latency:** `{round(self.bot.latency * 1000)}ms`",
            color=config.EMBED_COLOR
        )
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="invite", description="Get bot invite link")
    async def invite(self, ctx):
        embed = discord.Embed(
            title=f"Invite {self.bot.user.name}",
            description=f"[Click here to invite me!]({config.INVITE_URL})",
            color=config.EMBED_COLOR
        )
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="botinfo", description="Bot information")
    async def botinfo(self, ctx):
        embed = discord.Embed(
            title=f"{self.bot.user.name} Information",
            color=config.EMBED_COLOR
        )
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        embed.add_field(name="Servers", value=len(self.bot.guilds))
        embed.add_field(name="Users", value=sum(g.member_count for g in self.bot.guilds))
        embed.add_field(name="Commands", value=len(set(self.bot.walk_commands())))
        embed.add_field(name="Prefix", value=f"`{config.PREFIX}`")
        embed.add_field(name="Latency", value=f"`{round(self.bot.latency*1000)}ms`")
        embed.add_field(name="Modules", value=len(MODULES))
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(General(bot))