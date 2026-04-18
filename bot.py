import discord
import os
import random
import requests
from discord.ext import commands

intents = discord.Intents.default()

intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.event

async def on_ready():

    print(f'We have logged in as {bot.user}')

@bot.command()

async def hello(ctx):

    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()

async def calentamiento(ctx):

    await ctx.send(f"¡Hola voy a enseñarte sobre el calentamiento global![Si,No]")

@bot.command()

async def Si(ctx):
        
    await ctx.send(f"El calentamiento global es el aumento rápido de la temperatura de la Tierra causado por la acumulación de gases (como el CO_2) que atrapan el calor en la atmósfera. [causas]")

@bot.command()

async def No(ctx):

    await ctx.send(f"Owww... Que pena...")

@bot.command()

async def causas(ctx):

    await ctx.send(f"Causas principales de forma directa, Quema de combustibles fósiles: El uso de carbón, petróleo y gas para electricidad y transporte libera grandes cantidades de CO_2.Deforestación: La tala de selvas y bosques eliminan los arboles que absorben el carbono de la atmósfera.Ganadería industrial: Las vacas y ovejas producen grandes cantidades de metano durante su digestión.Uso de fertilizantes: El sector agrícola utiliza productos que liberan óxido nitroso, un gas de efecto invernadero muy potente.Residuos sólidos: La basura en vertederos genera gases contaminantes mientras se descompone.[consecuencias]")

@bot.command()

async def consecuencias(ctx):

    await ctx.send(f"")

@bot.command()

async def solucion(ctx):

    await ctx.send(f"A Nivel Global e Industrial, Transición Energética: Sustituir el carbón, petróleo y gas por energías renovables (solar, eólica e hidroeléctrica) para descarbonizar la red eléctrica. Protección de Ecosistemas: Detener la deforestación y restaurar bosques y manglares, que actúan como sumideros naturales de carbono. Agricultura Sostenible: Reducir el uso de fertilizantes químicos y mejorar la gestión del ganado para disminuir las emisiones de metano. A Nivel Individual (Acciones Directas), Eficiencia en el Transporte: Priorizar el uso de bicicleta, transporte público o vehículos eléctricos para reducir la huella de carbono personal. Consumo Responsable: Aplicar las "3 R" (Reducir, Reutilizar y Reciclar) y preferir productos con menos empaques de plástico. Ahorro Energético: Usar bombillas LED, apagar dispositivos que no se usen y mejorar el aislamiento térmico en el hogar para consumir menos calefacción o aire acondicionado.")

@bot.command()

async def heh(ctx, count_heh = 5):

    await ctx.send("he" * count_heh)

@bot.command()

async def meme(ctx):
    
    img_name = random.choice(os.listdir("images"))

    with open(f'images/{img_name}', 'rb') as f:
        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)

@bot.command('duck')
async def duck(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

bot.run("T")
