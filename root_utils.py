import subprocess

def su(cmd: str):
    """Run a shell command as root using su -c. Returns (out, err, code)."""
    full = ["su", "-c", cmd]
    try:
        r = subprocess.run(full, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           text=True, timeout=15)
        return r.stdout.strip(), r.stderr.strip(), r.returncode
    except Exception as e:
        return "", str(e), 1

def reboot():
    """Request device reboot (ROOT)."""
    return su("reboot")

def toggle_wifi(enable: bool = True):
    """Toggle WiFi using svc (ROOT)."""
    if enable:
        return su("svc wifi enable")
    else:
        return su("svc wifi disable")
