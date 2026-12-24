"""Translations for discord.py, as ``ezcord.I18N`` only works properly with py-cord."""

from pathlib import Path

import discord
import yaml
from discord import app_commands

LANG_DIR = Path(__file__).parent.parent / "lang"
DEFAULT_LANG = "en"


def load_languages(directory: Path) -> dict[str, dict]:
    """Load all YAML files of a directory, the file name is the language."""
    return {
        file.stem: yaml.safe_load(file.read_text(encoding="utf-8")) or {}
        for file in directory.glob("*.yaml")
    }


i18n_strings = load_languages(LANG_DIR)
i18n_commands = load_languages(LANG_DIR / "commands")


def get_lang(locale: discord.Locale) -> str:
    """Convert a Discord locale to a language, e.g. ``en-US`` to ``en``."""
    if locale.value in i18n_strings:
        return locale.value
    return locale.value.split("-")[0]


def t(interaction: discord.Interaction, key: str, **variables: object) -> str:
    """Get a text in the language of the user, e.g. ``t(interaction, "general.yes")``.

    Falls back to the default language and then to the key itself.
    """
    for lang in (get_lang(interaction.locale), DEFAULT_LANG):
        text = i18n_strings.get(lang, {})
        for part in key.split("."):
            text = text.get(part) if isinstance(text, dict) else None
        if isinstance(text, str):
            return text.format(**variables)
    return key


class CommandTranslator(app_commands.Translator):
    """Translates command names and descriptions with the files in ``lang/commands``."""

    async def translate(
        self,
        string: app_commands.locale_str,  # noqa: ARG002
        locale: discord.Locale,
        context: app_commands.TranslationContextTypes,
    ) -> str | None:
        location = context.location
        if location is app_commands.TranslationContextLocation.choice_name:
            return None  # Choices do not know which command they belong to

        translations = i18n_commands.get(get_lang(locale), {})
        if location.name.startswith("parameter"):
            command = translations.get(context.data.command.qualified_name) or {}
            entry = (command.get("options") or {}).get(context.data.name) or {}
        else:
            entry = translations.get(context.data.qualified_name) or {}

        return entry.get("name" if location.name.endswith("name") else "description")
