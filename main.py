import os
from pathlib import Path

import ezcord

from utils.bot import Bot

ezcord.set_log(console=True, log_format=ezcord.LogFormat.color_level_time)

# The cogs folder is loaded relative to the working directory. Without this, starting the bot from
# another folder would load no cogs and remove all registered slash commands.
os.chdir(Path(__file__).parent)


class TheBot(Bot):
    def __init__(self):
        super().__init__()


bot = TheBot()

if __name__ == "__main__":
    bot.run()
