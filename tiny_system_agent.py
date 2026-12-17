"""
    tiny_system_agent.py - A simple local AI agent with access to the system.
"""
from __future__ import annotations

import lib.system_tools as st
from lib import ai, nice_console

MODEL = "gemma4:e2b-mlx"
WORKDIR="./workspace/"

if __name__ == "__main__":
    nice_console.use()
   
    chat = ai.Chat(
        MODEL, 128, {
            "execute": st.make_local_execute(MODEL, WORKDIR),
            "write_file": st.make_write_file(WORKDIR)
        }
    )
    chat.say(input(">> "))
    chat.think(ai.show_message)
