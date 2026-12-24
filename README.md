# Bot-Template

A small Discord bot template based on [discord.py](https://github.com/Rapptz/discord.py),
[ezcord](https://github.com/tibue99/ezcord) and [dpy-i18n](https://github.com/x10Lukas/dpy-i18n).

This is a discord.py version of
[SilberGecko6917/Bot-Template](https://github.com/SilberGecko6917/Bot-Template), which uses py-cord.

## Setup

Python 3.13 or 3.14 is required.

1. Click **Use this template** on GitHub to create your own repository and clone it.
2. Create a virtual environment and install the dependencies.

   ```sh
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and insert your bot token. `ERROR_WEBHOOK_URL` is optional. Error
   reports contain tracebacks and user names, so use a private channel.
4. Enable all **Privileged Gateway Intents** for your bot in the
   [Discord Developer Portal](https://discord.com/developers/applications).
5. Start the bot with `python main.py`.

## Structure

| Path             | Content                                                      |
|------------------|--------------------------------------------------------------|
| `cogs/`          | Commands and events, files starting with `_` are not loaded  |
| `utils/bot.py`   | Bot settings (intents, language, status)                     |
| `lang/`          | Translations for messages                                    |
| `lang/commands/` | Translations for command names and descriptions              |

The slash commands are synced on every start. New commands can take a moment to show up, reload your
Discord client if they are missing.

## Translations

Translations use [dpy-i18n](https://github.com/x10Lukas/dpy-i18n). Keys in messages, embeds, button
labels and select placeholders are translated to the language of the user when you respond to an
interaction. The key is the path in `lang/<language>.yaml`, other arguments are used as variables:

```py
await interaction.response.send_message("general.cooldown", seconds=5)
```

Use `t()` if you need the text itself:

```py
from discord_i18n import t

text = t(interaction, "general.cooldown", seconds=5)
```

Command names and descriptions are translated with `lang/commands/<language>.yaml`. Use the key as
`locale_str` in the command:

```py
@app_commands.command(description=app_commands.locale_str("ping_description"))
```

To add a language, create a file with the language code (e.g. `fr.yaml`) in both folders. Regions are
ignored, so `en` is used for `en-US` and `en-GB`. Do not use `ezcord.I18N`, it does not work properly
with discord.py.

## Development

```sh
pip install -r requirements-dev.txt
prek install          # run all checks before each commit
prek run --all-files  # run all checks now
```

## License

[MIT](LICENSE)
