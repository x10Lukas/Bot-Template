import discord
import ezcord
from discord import app_commands


class Ping(ezcord.Cog):
    @app_commands.command(description="Show the latency of the bot")
    async def ping(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"Pong! {self.bot.latency * 1000:.0f} ms")


async def setup(bot: ezcord.Bot):
    await bot.add_cog(Ping(bot))
