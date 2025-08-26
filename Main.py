import discord
import asyncio
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

class StressTester(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.is_testing = False
        self.test_messages = [
            "Тестовое сообщение 1",
            "Проверка нагрузки сервера",
            "Тест производительности Discord",
            "Нагрузочное тестирование",
            "Сообщение для проверки"
        ]

    @commands.command()
    @commands.is_owner()
    async def stresstest(self, ctx, count: int = 10, delay: float = 0.5):
        """Тест нагрузки сервера (только для владельца)"""
        if count > 50:  # Лимит для безопасности
            await ctx.send("Максимум 50 сообщений для теста")
            return
            
        self.is_testing = True
        await ctx.send(f"🚀 Начинаю нагрузочный тест: {count} сообщений")
        
        for i in range(count):
            if not self.is_testing:
                break
                
            message = f"{random.choice(self.test_messages)} [{i+1}/{count}]"
            try:
                await ctx.send(message)
                await asyncio.sleep(delay)
            except Exception as e:
                await ctx.send(f"Ошибка: {e}")
                break
                
        await ctx.send("✅ Тест завершен")

    @commands.command()
    @commands.is_owner()
    async def stoptest(self, ctx):
        """Остановить тест"""
        self.is_testing = False
        await ctx.send("⏹️ Тест остановлен")

async def setup(bot):
    await bot.add_cog(StressTester(bot))

@bot.event
async def on_ready():
    print(f'Тестовый бот {bot.user} готов')

# ЗАПУСК
bot.run("MTQwOTY3ODE5NTU4NTcxNjMwNQ.GEkdEr.YrONK3L5Wq7vZK90U0D9_hiL3-ByAElM_yK6T4")
