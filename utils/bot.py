import discord
import ezcord
from discord import app_commands
from discord.ext import commands

from utils import env
from utils.i18n import CommandTranslator, t


class Bot(ezcord.Bot):
    def __init__(self):
        super().__init__(
            intents=discord.Intents.all(),
            error_webhook_url=env.ERROR_WEBHOOK_URL,
            language="en",
            default_language="en",
            command_prefix=commands.when_mentioned,
            help_command=None,
            allowed_contexts=app_commands.AppCommandContext(guild=True),
            allowed_installs=app_commands.AppInstallationType(guild=True),
        )
        self.tree.on_error = self.on_app_command_error

        self.load_cogs()
        self.add_status_changer(
            [
                "{user_count} Users",
                "{guild_count} Guilds",
            ]
        )

    async def setup_hook(self):
        await super().setup_hook()  # Loads the cogs
        await self.tree.set_translator(CommandTranslator())
        await self.tree.sync()

    async def on_app_command_error(
        self, interaction: discord.Interaction, error: app_commands.AppCommandError
    ):
        # EzCord only handles the cooldown error of prefix commands
        if isinstance(error, app_commands.CommandOnCooldown):
            seconds = f"{error.retry_after:.0f}"
            await ezcord.emb.error(interaction, t(interaction, "general.cooldown", seconds=seconds))
            return

        await self._error_event(interaction, error)
