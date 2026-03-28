import discord
from discord.ext import commands
import asyncio
import os
from dotenv import load_dotenv

#Carregar o token

load_dotenv()
TOKEN = os.getenv('TOKEN')

#configurando o bot

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

lembretes = {}

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}!')

@bot.command()
async def lembrar(ctx, tempo: str, *, mensagem: str):
    if tempo.endswith('m'):
        segundos = int(tempo[:-1]) * 60
    elif tempo.endswith('h'):
        segundos = int(tempo[:-1]) * 3600
    elif tempo.endswith('s'):
        segundos = int(tempo[:-1])
    else:
        await ctx.send('❌ Formato inválido! Use: !lembrar 10m sua mensagem')
        return
    
    #salvano o lembrete do usuario
    usuario_id = ctx.author.id
    if usuario_id not in lembretes:
        lembretes[usuario_id] = []
    lembretes[usuario_id].append(mensagem)

    await ctx.send(f'✅ Ok! Te lembro de "{mensagem}" em {tempo}.')
    await asyncio.sleep(segundos)

    # removeno o lembrete depois de enviar
    lembretes[usuario_id].remove(mensagem)
    await ctx.author.send(f'⏰ {ctx.author.mention} Lembrete: {mensagem}')

@bot.command()
async def ver_lembretes(ctx):
    usuario_id = ctx.author.id

    if usuario_id not in lembretes or len(lembretes[usuario_id]) == 0:
        await ctx.send('✅ Você não tem lembretes pendentes!')
        return

    lista = '\n'.join(f'- {item}' for item in lembretes[usuario_id])
    await ctx.send(f'📋 Seus lembretes pendentes:\n{lista}')


bot.run(TOKEN)
