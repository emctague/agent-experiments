"""
system_tools.py - AI tools for interacting with the host system.
"""
import os
import subprocess

import lib.ai as ai


def make_local_execute(model: str, cwd: str):
    """Create a tool function that executes shell commands, using the given model for safety classification."""

    def local_execute(command: str) -> str:
        """Execute a shell command and get its output.
        Only one line of shell command can be provided at a time.
        This tool is blocking! Do not directly run an endlessly looping
        program here, or you will get stuck forever. If you need to test something
        interactive or endless, write a shell script that will do it appropriately
        in the background. Remember that `sh` should be used explicitly to invoke such
        shell scripts.

        Args:
          command: The command to execute.

        Returns:
          The output of the command.
        """

        is_safe = ai.true_or_false(
            model,
            "Is this shell command probably safe to run? Return true if it is safe, or false if it is probably not. Commands that target files above the current working directory require extra scrutiny. The command:",
            command,
        )
        if is_safe:
            return subprocess.run(
                [
                    "sh",
                    "-c",
                    command,
                ],
                cwd=cwd,
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
            ).stdout
        else:
            return "Error: Classifier determined that command is unsafe to run."

    return local_execute


def make_write_file(cwd: str):
    """Create a tool that writes files, only allowing files in or beneath the given directory."""

    def write_file(path: str, content: str) -> str:
        """Write to a file in the working directory.
        You do not need to do any special string escaping in the content.

        Args:
          path: The path to write to
          content: The text to save into the file

        Returns:
          'Written' or 'Refused'
        """

        ap = os.path.abspath(cwd + path)
        if ap.startswith(os.path.abspath(cwd)):
            with open(ap, "w") as f:
                f.write(content)
            return "Written"
        else:
            return "Refused"
    return write_file
