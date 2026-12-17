"""
action_agent.py - An agent for keeping track of 'action items' / tasks to be done.

This agent is designed to be run on a schedule (e.g. a cron job).

It ingests incoming events (emails, text messages, notes from the user, whatever else
is integrated) and uses them to create, edit and delete items in the system's reminders
(using `remindctl`.)

Events should be written to the file EVENT_LOG.md before running the agent.
It will recieve these events as input and then clear the log after running.
"""

import subprocess

from lib import ai, mlx


def run(command: list[str]) -> str:
    return subprocess.run(
        command, check=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
    ).stdout


def add_reminder(title: str) -> str:
    """
    Adds a reminder to the user's reminders.
    Accepts the title of the reminder. Be short but specific.
    """
    return run(["remindctl", "add", "--", title])
 

def complete_reminder(id: str) -> str:
    """
    Marks a reminder as completed.
    Accepts the reminder's unique ID.
    """
    return run(["remindctl", "complete", "--", id])
 

if __name__ == "__main__":
    MODEL = mlx.mlxify("gemma4:e2b")
    LOG_FILE = "EVENT_LOG.md"

    with open(LOG_FILE, "r+") as file:
        event_log = file.read()
        file.truncate(0)

    chat = ai.Chat(
        MODEL,
        1024,
        {"add_reminder": add_reminder, "complete_reminder": complete_reminder},
    )

    chat.say(
        """
    You are responsible for keeping track of the user's action items - tasks the user    
    might want to get done. You will be shown the current state of the user's reminders,
    and a set of incoming messages - emails, text messages, notes from the user, etc.  
    Based on these new incoming messages, identify things the user might want to be reminded
    to do, and things currently in the reminders list that are now irrelevant / complete.
    Use the tools provided to you to update the reminders list.

    Events / messages:
    """,
        ai.Role.SYSTEM,
    )

    chat.say(event_log)

    chat.say("The user's current reminders are as follows:", ai.Role.SYSTEM)
    chat.say(run(["remindctl", "open", "--format", "table"]))
    chat.think(ai.show_message)
