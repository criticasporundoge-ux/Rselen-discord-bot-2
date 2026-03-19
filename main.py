import asyncio
import discord
from discord.ext import commands

from config import BOT_TOKEN
from keep_alive import keep_alive

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

EXTENSIONS = [
    "systems.message_rewards",
    "systems.economy",
    "systems.leaderboard",
    "systems.casino",
    "systems.fun_announcements",
]


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    print("------")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash command(s).")
    except Exception as e:
        print(f"Failed to sync commands: {e}")


@bot.event
async def on_command_error(ctx: commands.Context, error: commands.CommandError):
    if isinstance(error, commands.CommandNotFound):
        return
    print(f"Command error: {error}")


async def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN no está configurado en las variables de entorno.")

    keep_alive()

    async with bot:
        for extension in EXTENSIONS:
            try:
                await bot.load_extension(extension)
                print(f"Loaded extension: {extension}")
            except Exception as e:
                print(f"Failed to load extension {extension}: {e}")

        await bot.start(BOT_TOKEN)


if __name__ == "__main__":
    asyncio.run(main())