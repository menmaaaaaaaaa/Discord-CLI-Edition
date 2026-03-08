import discord
import asyncio
import sys
import os
import datetime

from prompt_toolkit import PromptSession
from prompt_toolkit.patch_stdout import patch_stdout
from prompt_toolkit.shortcuts import radiolist_dialog
from prompt_toolkit.application import in_terminal
import colorama
colorama.init()

TOKEN = "YOUR BOT TOKEN"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR, "logs")

if not os.path.exists(LOG_DIR):
    print(f"致命的エラー: ログディレクトリが見つかりません: {LOG_DIR}")
    sys.exit(1)

LOG_FILE = os.path.join(LOG_DIR, "discord.log")

log_enabled = False 

def write_log(message, level="INFO", force=False):
    """
    ログを書き込む関数
    force=True にすると、log_enabledがFalseでも強制的に書き込む（起動・エラー用）
    """
    if log_enabled or force:
        try:
            now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(LOG_FILE, 'a', encoding='utf-8') as f:
                f.write(f"[{now}] [{level}] {message}\n")
        except Exception as e:
        
            print(f"ログの書き込みに失敗しました: {e}")


write_log("--- DCE Session Initialized ---", level="SYSTEM", force=True)

print(f"Success: {LOG_FILE} を準備しました。")

def main():
    write_log("DCE V3.0 Starting...", force=True)
    
    write_log("Discord connection established.") 

if __name__ == "__main__":
    main()

RESET = "\033[0m"
COLOR_SELF = "\033[92m"
COLOR_SYSTEM = "\033[93m"
COLOR_ERROR = "\033[91m"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

client = discord.Client(intents=intents)

session = PromptSession()

current_guild = None
current_channel = None

server_index = []
channel_index = []

def write_log(message, level="INFO", force=False):
    if log_enabled or force:
        try:
            now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(LOG_FILE, 'a', encoding='utf-8') as f:
                f.write(f"[{now}] [{level}] {message}\n")
        except Exception as e:
            print(f"ログ書き込み失敗: {e}")


def banner():
    print(r"""
╔═══════════════════════════════════════════════════════╗
║                                                       ║
║  ██████╗ ██╗███████╗ ██████╗ ██████╗ ██████╗ ██████╗  ║
║  ██╔══██╗██║██╔════╝██╔════╝██╔═══██╗██╔══██╗██╔══██╗ ║
║  ██║  ██║██║███████╗██║     ██║   ██║██████╔╝██║  ██║ ║
║  ██║  ██║██║╚════██║██║     ██║   ██║██╔══██╗██║  ██║ ║
║  ██████╔╝██║███████║╚██████╗╚██████╔╝██║  ██║██████╔╝ ║
║  ╚═════╝ ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚═════╝  ║
║                                                       ║
║                Discord CLI Edition                    ║
║                                                       ║
╚═══════════════════════════════════════════════════════╝
""")


def help_menu():
    print("""
========== COMMAND LIST ==========
        
/server list (List of servers containing BOTs)
/server sl (To the server selection screen)

/ch list (List of channels on the selected server)
/ch sl (To the channel selection screen)

/send [message] (Send a message to the channel)
/history [count] (View message history)
/menber (Display members on the server)

/log sl (To the log selection screen)
          
/help (List of Commands)         
/clear (clear chat)
/exit (Exit Discord CLI Edition)

==================================
""")


def prompt():

    if current_guild and current_channel:
        return f"[{current_guild.name}/{current_channel.name}]> "

    if current_guild:
        return f"[{current_guild.name}]> "

    return "[no server]> "


async def console_input():

    global current_guild
    global current_channel
    global server_index
    global channel_index
    global log_enabled

    await client.wait_until_ready()

    while not client.is_closed():

        with patch_stdout():
            cmd = await session.prompt_async(prompt())

        if not cmd:
            continue

        args = cmd.split()

        if cmd == "/help":
            help_menu()
            continue

        if cmd == "/log sl":
            async with in_terminal():
                result = await radiolist_dialog(
                    title="Log Setting",
                    text="Enable chat logging?",
                    values=[
                        (True, "Enable logging"),
                        (False, "Disable logging")
                    ]
                ).run_async()

            if result is not None:
                log_enabled = result
                
                status_text = "ENABLED" if log_enabled else "DISABLED"
                write_log(f"User changed log setting to: {status_text}", level="SYSTEM", force=True)
                
                if log_enabled:
                    print(f"{COLOR_SYSTEM}Log enabled{RESET}")
                else:
                    print(f"{COLOR_SYSTEM}Log disabled{RESET}")

            continue

        if cmd == "/server list":

            server_index = list(client.guilds)

            print("\nServers:")

            for i, g in enumerate(server_index, start=1):
                print(f"{i}. {g.name}")

            print()
            continue

        if cmd == "/server sl":

            server_index = list(client.guilds)

            async with in_terminal():
                result = await radiolist_dialog(
                    title="Server Select",
                    text="Select Server",
                    values=[(i, g.name) for i, g in enumerate(server_index)]
                ).run_async()

            if result is not None:

                current_guild = server_index[result]
                current_channel = None

                print(f"{COLOR_SYSTEM}Server switched -> {current_guild.name}{RESET}")

                write_log(f"\n[{current_guild.name}/]")

            continue

        if cmd == "/ch list":

            if not current_guild:
                print(f"{COLOR_ERROR}Server not selected{RESET}")
                continue

            channel_index = list(current_guild.text_channels)

            print(f"\nChannels in {current_guild.name}")

            for i, ch in enumerate(channel_index, start=1):
                print(f"{i}. {ch.name}")

            print()
            continue

        if cmd == "/ch sl":

            if not current_guild:
                print(f"{COLOR_ERROR}Server not selected{RESET}")
                continue

            channel_index = list(current_guild.text_channels)

            async with in_terminal():
                result = await radiolist_dialog(
                    title="Channel Select",
                    text=current_guild.name,
                    values=[(i, ch.name) for i, ch in enumerate(channel_index)]
                ).run_async()

            if result is not None:

                current_channel = channel_index[result]

                print(f"{COLOR_SYSTEM}Channel switched -> #{current_channel.name}{RESET}")

                write_log(f"\n[{current_guild.name}/{current_channel.name}]")

            continue

        if args[0] == "/send":

            if not current_channel:
                print(f"{COLOR_ERROR}Channel not selected{RESET}")
                continue

            msg = " ".join(args[1:])

            await current_channel.send(msg)

            print(f"{COLOR_SELF}you: {msg}{RESET}")

            write_log(f"you: {msg}")

            continue

        if args[0] == "/history":

            if not current_channel:
                print(f"{COLOR_ERROR}Channel not selected{RESET}")
                continue

            limit = 10

            if len(args) >= 2:
                try:
                    limit = int(args[1])
                except:
                    pass

            print()

            messages = [msg async for msg in current_channel.history(limit=limit)]
            messages.reverse()

            for msg in messages:

                time = (msg.created_at + datetime.timedelta(hours=9)).strftime("%H:%M")

                content = msg.content.replace("\n", " ")

                if msg.author == client.user:
                    print(f"{COLOR_SELF}[{time}] you: {content}{RESET}")
                else:
                    print(f"[{time}] {msg.author.name}: {content}")

            print()
            continue

        if cmd == "/menber":

            if not current_guild:
                print(f"{COLOR_ERROR}Server not selected{RESET}")
                continue

            for i, member in enumerate(current_guild.members, start=1):
                print(f"{i}. {member.name}")

            print()
            continue
        if cmd == "/clear":
            print("\033[H\033[J", end="", flush=True)
            banner()
            help_menu()
            print(f"{COLOR_SYSTEM}Console cleared.{RESET}")
            continue
       
        if cmd == "/exit":

            print(f"{COLOR_SYSTEM}Shutting down...{RESET}")
            await client.close()
            sys.exit()

        print(f"{COLOR_ERROR}Unknown command{RESET}")


@client.event
async def on_ready():

    banner()

    print(f"{COLOR_SYSTEM}Login: {client.user}{RESET}")
    print(f"{COLOR_SYSTEM}Guild count: {len(client.guilds)}{RESET}")

    help_menu()

    asyncio.create_task(console_input())


@client.event
async def on_message(message):

    if message.author.bot:
        return

    if message.channel != current_channel:
        return

    with patch_stdout():

        time = (message.created_at + datetime.timedelta(hours=9)).strftime("%H:%M")

        content = message.content.replace("\n", " ")

        if message.author == client.user:
            print(f"{COLOR_SELF}[{time}] you: {content}{RESET}")
            write_log(f"[{time}] you: {content}")
        else:
            print(f"[{time}] {message.author.name}: {content}")
            write_log(f"[{time}] {message.author.name}: {content}")


client.run(TOKEN)