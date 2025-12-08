import subprocess

def su(cmd):
    return subprocess.getoutput(f"su -c '{cmd}'")
