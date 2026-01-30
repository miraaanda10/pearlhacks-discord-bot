import discord
import pandas as pd
import numpy as np
import torch
from discord.ext import commands
from transformers import AutoModel, AutoTokenizer
from sklearn.metrics.pairwise import cosine_similarity

# SSL context (if needed)
import aiohttp
import ssl

ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

# Define intents properly
intents = discord.Intents.default()
intents.message_content = True  # Enable message content intent

# Initialize the bot
bot = commands.Bot(command_prefix='!', intents=intents)

# File and model setup
file_path1 = '/Users/zhaizhilin/pearlhacks-workspace/setup/test/chatbot.xlsx'
qa_data = pd.read_excel(file_path1)

# Verify and clean column names
qa_data.rename(columns=lambda x: x.strip(), inplace=True)
if 'question:' not in qa_data.columns:
    raise ValueError("The Excel file does not contain a 'question' column.")

model_name = 'sentence-transformers/all-MiniLM-L6-v2'
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModel.from_pretrained(model_name)

def get_embedding(text):
    inputs = tokenizer(text, return_tensors='pt', truncation=True, padding=True)
    with torch.no_grad():
        outputs = model(**inputs)
    embeddings = outputs.last_hidden_state.mean(dim=1)
    return embeddings.numpy()

# Handle embedding calculation
try:
    qa_data['Embedding'] = qa_data['question:'].apply(lambda x: get_embedding(x) if isinstance(x, str) else None)
except Exception as e:
    print(f"Error while embedding: {e}")

# Bot events
@bot.event
async def on_ready():
    print(f'✅ Logged in as {bot.user}')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    user_question = message.content.strip()

    user_embedding = get_embedding(user_question)

    question_embeddings = np.vstack(qa_data['Embedding'].dropna().values)

    similarities = cosine_similarity(user_embedding, question_embeddings)[0]

    max_sim_idx = np.argmax(similarities)
    max_similarity = similarities[max_sim_idx]

    similarity_threshold = 0.7  # Adjust threshold as needed

    if max_similarity >= similarity_threshold:
        answer = qa_data.iloc[max_sim_idx]['answer:']
        await message.channel.send(answer)
    else:
        await message.channel.send("Sorry, I don't know the answer. Please contact directors for further help.")

    await bot.process_commands(message)

bot.run('YOUR_BOT_TOKEN')