"""Hourly checks for stable Hearth Audio releases."""
import json
import re
import threading
import urllib.error
import urllib.request
import time

VERSION = "0.3.0"
API = "https://api.github.com/repos/wesleymead/hearth-audio/releases/latest"
status = {"installed": VERSION, "message": "Checking GitHub…", "available": False}


def latest():
    with urllib.request.urlopen(API, timeout=12) as response:
        tag = json.load(response)["tag_name"]
    match = re.fullmatch(r"v(\d{1,4})\.(\d{1,4})\.(\d{1,4})", tag)
    if not match:
        raise ValueError("Expected a stable vX.Y.Z release tag")
    return tag, tuple(map(int, match.groups())) > tuple(map(int, VERSION.split(".")))


def monitor():
    global status
    while True:
        try:
            tag, available = latest()
            message = f"{tag} available" if available else "Up to date"
        except urllib.error.HTTPError as exc:
            available = False
            message = "No published release found" if exc.code == 404 else f"GitHub returned {exc.code}"
        except (OSError, KeyError, ValueError) as exc:
            available, message = False, f"Update check failed: {exc}"
        status = {"installed": VERSION, "available": available, "message": message}
        time.sleep(3600)


def start():
    threading.Thread(target=monitor, daemon=True, name="release-check").start()
