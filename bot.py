
import os
import discord
from discord import app_commands

TOKEN = os.environ["DISCORD_TOKEN"]

class AuthBot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = AuthBot()

@bot.event
async def on_ready():
    print(f"AUTH KEY BOT online: {bot.user}")

@bot.tree.command(name="getkey", description="Bắt đầu lấy key")
async def getkey(interaction: discord.Interaction):
    await interaction.response.send_message(
        "🔑 Bắt đầu lấy key!\n"
        "Hoàn thành xác minh tại:\n"
        "https://authtool.app/",
        ephemeral=True
    )

@bot.tree.command(name="status", description="Kiểm tra trạng thái bot")
async def status(interaction: discord.Interaction):
    await interaction.response.send_message(
        "🟢 AUTH KEY BOT đang hoạt động!",
        ephemeral=True
    )

@bot.tree.command(name="help", description="Hướng dẫn sử dụng")
async def help_command(interaction: discord.Interaction):
    await interaction.response.send_message(
        "Lệnh: /getkey, /status, /help",
        ephemeral=True
    )

bot.run(TOKEN)
