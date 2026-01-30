import discord

# Create a new client instance
client = discord.Client(intents=discord.Intents.default())

# Define auto-reply rules
autoReplies = {
    "hello": "Hi there! How can I help you today?",
    "how are you?": "I'm just a bot, but I'm doing great! 😊",
    "bye": "Goodbye! Have a great day!"
}

@client.event
async def on_ready():
    print(f'Bot has logged in as {client.user}')

@client.event
async def on_message(message):
    # Ignore messages from bots (including itself)
    if message.author == client.user:
        return

    # Convert the message content to lowercase for case-insensitive matching
    user_message = message.content.lower()

    # Check if the message content matches any of the auto-reply rules
    if user_message in autoReplies:
        reply = autoReplies[user_message]
        # Send the corresponding reply
        await message.channel.send(reply)

# Log in to Discord with your bot's token
client.run('YOUR_DISCORD_BOT_TOKEN')