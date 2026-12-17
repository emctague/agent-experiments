# agent-experiments

This repository houses experiments in creating offline / local AI agents
powered by ollama. The goal is to see what useful work can be done with smaller models.

## WARNING

Some of the agents in this repository can run arbitrary commands on your system.
In these situations, another AI instance is asked to classify whether or not the command is safe to run.
This is probably not perfectly reliable, and there is a slim but real chance the agent could `rm -rf /`
on a whim, or otherwise get up to shenanigans.
You might want to run these agents in a sandbox environment!

## Agents

### tiny_system_agent.py 

This is your typical command-line agent, suitable for coding and other system tasks.
You write prompts, it writes files and runs commands for you in a workspace directory.

### action_agent.py

This agent is inspired by "ambient agents" and AI assistants.
It reads incoming events - emails, text messages, etc. - and updates your reminders in response.

It uses `remindctl` to interact with your apple reminders from a mac.
It reads events from a file called `EVENT_LOG.md` - to integrate a new event source, simply set it up to append
incoming events to this file.

It is meant to be run on a schedule, or to be set up to trigger after each event is written.

