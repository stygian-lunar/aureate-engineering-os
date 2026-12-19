# Intentional fixture only. Never import from application runtime.
import subprocess

def vulnerable_command(user_input):
    return subprocess.run("ping " + user_input, shell=True)
