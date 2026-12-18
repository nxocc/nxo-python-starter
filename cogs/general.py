import discord
from discord import app_commands
from discord.ext import commands

import config
from utils.ui import card


class General(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="ping", description="Check the bot's latency.")
    @app_commands.checks.cooldown(1, 5.0)
    async def ping(self, interaction: discord.Interaction) -> None:
        latency = round(self.bot.latency * 1000)
        await interaction.response.send_message(
            view=card("Pong!", f"Latency: **{latency} ms**"),
            ephemeral=True,
        )

    @app_commands.command(name="info", description="Information about this bot.")
    @app_commands.checks.cooldown(1, 10.0)
    async def info(self, interaction: discord.Interaction) -> None:
        body = (
            "A clean Python starter bot by **nxo.cc**.\n"
            "Built with discord.py and Components V2.\n\n"
            f"**Servers:** {len(self.bot.guilds)}\n"
            f"**discord.py:** {discord.__version__}"
        )
        await interaction.response.send_message(
            view=card(
                "nxo.cc Starter Bot",
                body,
                footer="nxoc.de",
                buttons=[("Website", config.WEBSITE_URL), ("Discord", config.DISCORD_URL)],
            )
        )

    @app_commands.command(name="userinfo", description="Show information about a member.")
    @app_commands.describe(member="The member to look up (default: you)")
    @app_commands.guild_only()
    @app_commands.checks.cooldown(1, 5.0)
    async def userinfo(self, interaction: discord.Interaction, member: discord.Member | None = None) -> None:
        member = member or interaction.user

        joined = discord.utils.format_dt(member.joined_at, "R") if member.joined_at else "Unknown"
        created = discord.utils.format_dt(member.created_at, "R")
        roles = len(member.roles) - 1  # without @everyone

        body = (
            f"**User:** {member.mention}\n"
            f"**ID:** `{member.id}`\n"
            f"**Account created:** {created}\n"
            f"**Joined server:** {joined}\n"
            f"**Roles:** {roles}"
        )
        await interaction.response.send_message(
            view=card(member.display_name, body, thumbnail=member.display_avatar.url),
            ephemeral=True,
        )


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(General(bot))
