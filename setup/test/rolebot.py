import discord
from discord.ext import commands
import pandas as pd

# replace with your actual bot token
TOKEN = ""

EXCEL_PATH = "roles.xlsx"

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


def load_role_mapping():
    """
    Excel columns:
    discord_id | role
    """
    df = pd.read_excel(EXCEL_PATH, dtype={"discord_id": str})
    df["discord_id"] = df["discord_id"].astype(str).str.strip()
    df["role"] = df["role"].astype(str).str.strip()
    return dict(zip(df["discord_id"], df["role"]))


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.event
async def on_member_join(member):
    print(f"{member.name} joined {member.guild.name} (id={member.id})")

    try:
        role_map = load_role_mapping()
    except Exception as e:
        print(f"[ERROR] Cannot read Excel: {e}")
        return

    uid = str(member.id)

    if uid not in role_map:
        print(f"[SKIP] No role mapping for {uid}")
        return

    role_name = role_map[uid]
    role = discord.utils.get(member.guild.roles, name=role_name)

    if role is None:
        print(f"[ERROR] Role '{role_name}' not found in server")
        return

    try:
        await member.add_roles(role)
        print(f"[OK] Assigned '{role_name}' to {member.name}")
    except Exception as e:
        print(f"[ERROR] Failed to assign role: {e}")


bot.run(TOKEN)