"""Provides readline history!"""

def use():
    import readline 
    import atexit

    HISTFILE = ".agent_history"

    # set up readline for a nice command-line experience. :)
    try:
        readline.read_history_file(HISTFILE)
        readline.set_history_length(1000)
    except FileNotFoundError:
        pass

    atexit.register(readline.write_history_file, HISTFILE)


