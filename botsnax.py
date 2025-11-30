# bot.py
import os
import random as rnd
import discord
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
GUILD = os.getenv('DISCORD_GUILD')
DISCORD_CHANNEL = os.getenv('DISCORD_CHANNEL')


intents = discord.Intents.all()

client = discord.Client(intents=intents)

admins = [392326911596036106] # add your discord ID, or the discord ID of users you want to have admin status. The current one is just a placeholder

@client.event
async def on_ready():
    print(f'{client.user} is connected to the following guilds:')
    for guild in client.guilds:
        print(f'{guild.name} (id: {guild.id})')
    print('----------------------------')
    
    guild = client.get_guild(int(GUILD))
    if guild:
        channel = guild.get_channel(int(DISCORD_CHANNEL))
        if channel:
            await channel.send('the bot has come online for testing purposes')
            print(f'Message sent to channel {channel.name} in guild {guild.name}')
        else:
            print(f'Could not find channel with ID: {DISCORD_CHANNEL} in guild {guild.name}')
    else:
        print(f'Could not find guild with ID: {GUILD}')

@client.event
async def on_message(message):

    a = rnd.randint(1,25) # adjust the second number to increase or decrease the odds of a snak spawning

    print(f'{message.author.id}, {message.author}: {message.content}: ' + str(a)) # can be removed, just a nice monitoring thing

########### SNACKPACK###########
#yes I know this code sucks, but it works
    if '!snakpack' in message.content:
        try:
            pack_num = int(message.content[10:])
        except:
            await message.channel.send(f'sorry but {message.content[10:]} is not viable input')
            return
        print(f'{message.author.id}, {message.author} opened their snakpack') # can be removed, just a nice monitoring thing
        if os.path.exists('snakpacks/' +str(message.author.id) + '.txt'):
            with open('snakpacks/' +str(message.author.id) + '.txt') as f:
                temp_list = f.read().split(',')
                try:
                    if pack_num-1 < 0:
                        await message.channel.send(f'sorry but {pack_num} does not match any snak in your snakpack')
                    else:
                        await message.channel.send(temp_list[pack_num-1])
                        #TODO send billede med når de er downloadet
                except:
                    await message.channel.send('sorry but ' + str(pack_num) + ' does not match any snak in your snakpack')
        else:
            await message.channel.send("It doesn't look like you have a snakpack... \nSo I made one for you!")
            with open('snakpacks/' + str(message.author.id) + '.txt', 'w') as f:
                f.write(f'{message.author}')

########### CATCH ###########

    elif '!catch' in message.content and not message.author.bot:
        #print(message.content[7:])
        snak_catch = message.content[7:]
        try:
            with open('snaks/current_snak.txt') as y:
                curr_snak = y.readlines()
                current_snak = curr_snak[0].strip()
                
                            
            if snak_catch.lower() == current_snak and current_snak != '':
                await message.channel.send(f'{message.author} caught the {current_snak}')
                with open('snaks/current_snak.txt', 'w') as h:
                    h.write ('')
                with open(f'snakpacks/{message.author.id}.txt', 'a') as g:
                    g.writelines(f'{current_snak},\n')
                current_snak = ''    
            elif current_snak == '':
                await message.channel.send("There currently doesn't seem to be any snaks to catch")
            else:
                await message.channel.send(f'{message.content [7:]} is not correct')            

        except:
            await message.channel.send("There's no bugsnax to catch at the moment")

########### ADMIN COMMANDS ###########
                
                
    elif '!spawn' in message.content:
        print(message.content[7:])
        if message.author.id in admins:
            try:
                with open('snaks/snak_names.txt') as snak_list:
                    snak_lines = snak_list.readlines()
                    snak_name = snak_lines[int(message.content[7:]) - 1]
                    await message.channel.send(str(f'{message.author} summoned a snak\n'), file=discord.File(f'snaks/{message.content[7:]}.png')) 
                    with open('snaks/current_snak.txt', 'w') as cur_snak:
                        cur_snak.write(f'{snak_name}')
            except:
                await message.channel.send('An error occurred. Your message was either not a number or it was out of the range 1-112')
                    
    elif message.content == "!name" and message.author.id in admins:
        with open('snaks/current_snak.txt') as e:
            e_lines = e.readlines()
            e_curr = e_lines[0].strip()
            
            await message.channel.send(f'{e_curr}')
            
                    
########### SPAWN ###########     
                
    if a == 5:
        if not message.author.bot:
            rnd_f = rnd.randint(1,112)
            with open('snaks/snak_names.txt') as snak_list:
                snak_lines = snak_list.readlines()
                snak_name = snak_lines[rnd_f - 1].strip()
                
                await message.channel.send(f'a snak appeared', file=discord.File(f'snaks/{rnd_f}.png')) #TODO skal ændres, så navnet ikke kommer med i beskeden
                
                with open('snaks/current_snak.txt', 'w') as cur_snak:
                    cur_snak.write(f'{snak_name}')
                    

                
client.run(TOKEN)