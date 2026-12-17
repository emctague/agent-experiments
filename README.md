# agent-experiments

This repository houses experiments in creating offline / local AI agents
powered by ollama. The goal is to see what useful work can be done with smaller models.

## WARNING

Some of the agents in this repository can run arbitrary commands on your system.
In these situations, another AI instance is asked to classify whether or not the command is safe to run.
This is probably not perfectly reliable, and there is a slim but real chance the agent could `rm -rf /`
on a whim, or otherwise get up to shenanigans.
You might want to run these agents in a sandbox environment!

