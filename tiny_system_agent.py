"""
    tiny_system_agent.py - A simple local AI agent with access to the system.
"""
from lib import ai, mlx, nice_console, system_tools

MODEL = mlx.mlxify("gemma4:e2b")
WORKDIR="./workspace/"

if __name__ == "__main__":
    nice_console.use()
   
    chat = ai.Chat(
        MODEL, 128, {
            "execute": system_tools.make_local_execute(MODEL, WORKDIR),
            "write_file": system_tools.make_write_file(WORKDIR)
        }
    )
    chat.say(input(">> "))
    chat.think(ai.show_message)

