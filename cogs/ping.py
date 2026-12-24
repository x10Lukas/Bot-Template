import discord
import ezcord
from discord import app_commands


class Ping(ezcord.Cog):
    @app_commands.command(description=app_commands.locale_str("ping_description"))
    async def ping(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"Pong! {self.bot.latency * 1000:.0f} ms")


async def setup(bot: ezcord.Bot):
    await bot.add_cog(Ping(bot))
