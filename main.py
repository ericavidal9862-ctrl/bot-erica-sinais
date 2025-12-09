
import os
import random
import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.types import Message

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher()

jogos = [
    {
        "nome": "Rave Party Fever",
        "img": "https://i.imgur.com/oq5w5vz.jpeg",
        "provider": "PG Soft"
    },
    {
        "nome": "Sugar Rush",
        "img": "https://i.imgur.com/YnjRKbE.jpeg",
        "provider": "Pragmatic"
    },
    {
        "nome": "Gates of Olympus",
        "img": "https://i.imgur.com/lB9sANb.jpeg",
        "provider": "Pragmatic"
    }
]

estrategias = [
    "30 giros no modo NORMAL, aposta baixa, velocidade média.",
    "20 giros no TURBO, aposta mínima, buscando ativação.",
    "50 giros no modo AUTOMÁTICO, mantendo constância.",
    "25 giros variando apostas a cada 5 rodadas."
]

async def enviar_sinal():
    while True:
        jogo = random.choice(jogos)
        rtp = random.randint(82, 98)
        estrategia = random.choice(estrategias)

        mensagem = f'''
🎰 {jogo["nome"]} — {jogo["provider"]}

📊 RTP Atual: {rtp}%
🧠 Estratégia:
{estrategia}

⏳ Validade: 3 minutos
🔥 Pico de pagamento detectado!
'''

        try:
            await bot.send_photo(
                chat_id=os.getenv("CHAT_ID"),
                photo=jogo["img"],
                caption=mensagem,
                parse_mode="Markdown"
            )
        except Exception as e:
            logging.error(f"Erro ao enviar: {e}")

        await asyncio.sleep(180)

@dp.message()
async def receber(m: Message):
    await m.answer("🤖 Bot automático ativo!")

async def main():
    asyncio.create_task(enviar_sinal())
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
