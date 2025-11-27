# "https://media.giphy.com/media/YWf50NNii3r4k/giphy.gif"

import random
import time
import discord

botID = 82  # <------ change this to your BOT ID


# "https://blog.xrds.acm.org/wp-content/uploads/2018/07/kermit-gif.gif "
def setup():
    return " Hello welcome to the codewrangling timetable bot please tell me what you need today. "


# End of  method setup
timetables = {
    "timetable1": {},
    "timetable2": {},
    "timetable3": {}
}

def overheard(message, user):
    if "!log" in message:
        parts = message.split()
        if len(parts) == 5:  
            timetable_name, event_name, day, time = parts[1:]
            return log_event(timetable_name, event_name, day, time)
        else:
            return "Invalid format. Usage: !log <timetable_name> <event_name> <day> <time>"
    elif "!displaytimetable" in message:
        parts = message.split()
        if len(parts) == 2:
            timetable_name = parts[1]
            return display_timetable(timetable_name)
        else:
            return "Invalid format. Usage: !displaytimetable <timetable_name>"
    elif "!removeevent" in message:
        parts = message.split()
        if len(parts) == 3:
            timetable_name, event_index = parts[1:]
            return remove_event(timetable_name, event_index)
        else:
            return "Invalid format. Usage: !removeevent <timetable_name> <event_index>"
    elif "!renametimetable" in message:
        parts = message.split()
        if len(parts) == 3:
            old_timetable_name, new_timetable_name = parts[1:]
            return rename_timetable(old_timetable_name, new_timetable_name)
        else:
            return "Invalid format. Usage: !renametimetable <old_timetable_name> <new_timetable_name>"
    elif "!help" in message:
        return help_command()
    else:
        return "Invalid command."

def log_event(timetable_name, event_name, day, time):
    if timetable_name in timetables:
        timetable = timetables[timetable_name]
        if day not in timetable:
            timetable[day] = []
        timetable[day].append({"name": event_name, "time": time})
        return f"Event '{event_name}' logged successfully in '{timetable_name}'."
    else:
        return f"Timetable '{timetable_name}' does not exist."

def display_timetable(timetable_name):
    if timetable_name in timetables:
        timetable = timetables[timetable_name]
        if not timetable:
            return f"Timetable '{timetable_name}' is empty."
        timetable_str = f"Timetable '{timetable_name}':\n"
        for day, events in timetable.items():
            timetable_str += f"{day}:\n"
            for event in events:
                timetable_str += f"- {event['name']} at {event['time']}\n"
        return timetable_str
    else:
        return f"Timetable '{timetable_name}' does not exist."

def remove_event(timetable_name, event_index):
    if timetable_name in timetables:
        timetable = timetables[timetable_name]
        try:
            event_index = int(event_index)
            if event_index < 0:
                return "Event index must be a positive integer."
            for day, events in timetable.items():
                if 0 <= event_index < len(events):
                    removed_event = events.pop(event_index)
                    return f"Event '{removed_event['name']}' removed from '{timetable_name}' on '{day}'."
                event_index -= len(events)
            return "Invalid event index."
        except ValueError:
            return "Event index must be an integer."
    else:
        return f"Timetable '{timetable_name}' does not exist."

def rename_timetable(old_timetable_name, new_timetable_name):
    if old_timetable_name in timetables:
        if new_timetable_name not in timetables:
            timetables[new_timetable_name] = timetables.pop(old_timetable_name)
            return f"Timetable '{old_timetable_name}' renamed to '{new_timetable_name}'."
        else:
            return f"Timetable '{new_timetable_name}' already exists."
    else:
        return f"Timetable '{old_timetable_name}' does not exist."

def help_command():
    help_text = """
    Available commands:
    - !log <timetable_name> <event_name> <day> <time>: Log an event in the specified timetable.
    - !displaytimetable <timetable_name>: Display the events in the specified timetable.
    - !removeevent <timetable_name> <event_index>: Remove an event from the specified timetable.
    - !renametimetable <old_timetable_name> <new_timetable_name>: Rename a timetable.
    - !help: Display this help message.
    """
    return help_text










#####INGORE EVERYTHING BELOW FOR NOW ################
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

botChannel = "bot" + str(82)


@client.event
async def on_ready():
    print(f'{client.user} has connected to Discord! <')
    # print out serve name and id
    for guild in client.guilds:
        print("Server/Guild", guild.name, guild.id)
        # print out the members on this server.
        for member in guild.members:
            print("Member", member)

    time.sleep(3)

    for guildServer in client.guilds:
        chn = discord.utils.get(guildServer.text_channels, name=botChannel)
        print(f'{botChannel} found ', chn)
        message = setup()  # "I have arrived on " + botChannel
        if not (chn is None):
            await chn.send(content=message)


@client.event
async def on_member_join(member):
    await member.create_dm()
    await member.dm_channel.send(
        f'Hi {member.name}, welcome to my Discord server!'
    )


@client.event
async def on_message(message: discord.Message):
    # print( '***TELLS', message.author.name , client.user.name   )
    if message.author == client.user:
        return
    if message.author.name in client.user.name:
        return
    if message.channel.name != botChannel:
        return

    if "CodeWrangleBot" in message.author.name or "CodeWranglingBot" in message.author.name:
        return

    # print(  "** OK ", message.author.name , client.user.name  , ";", message.content, ":")

    response = overheard(message.content, message.author.name)  # "I hear what you say"
    await message.channel.send(response)


Tokens = []

TOKEN = Tokens[botID % len(Tokens)]
print(TOKEN, botID % len(Tokens))

DISCORD_GUILD = 'Codewrangling'
client.run(TOKEN)
