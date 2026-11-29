#! /usr/bin/env python3

"""Take screenshots of RedNotebook for the website and the AppStream metadata.

The script opens the example journal in this directory on 2026-01-10 and saves
screenshots of the edit and preview mode to web/screenshots/. RedNotebook runs
in a virtual X server (Xvfb, or Xephyr if Xvfb is missing) with a temporary
home directory and its own D-Bus session, so your configuration, journals and
running RedNotebook instances stay untouched.

Requirements on Debian and Ubuntu:

    sudo apt install xvfb xdotool imagemagick dbus optipng

optipng is optional and only used to make the PNG files smaller.
"""

import argparse
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path


DIR = Path(__file__).resolve().parent
REPO = DIR.parent.parent
EXAMPLE_JOURNAL = DIR / "example-journal"
OUTPUT_DIR = REPO / "web" / "screenshots"

DATE = "2026-01-10"
WIDTH = 960
HEIGHT = 640

GTK_SETTINGS = """\
[Settings]
gtk-theme-name=Adwaita
gtk-icon-theme-name=Adwaita
gtk-font-name=Cantarell 11
gtk-application-prefer-dark-theme=0
gtk-cursor-blink=false
"""

CONFIG = {
    "firstStart": 0,
    "mainFrameWidth": WIDTH,
    "mainFrameHeight": HEIGHT,
    "mainFrameMaximized": 0,
    "leftDividerPosition": 280,
    "spellcheck": 0,
    "autoSwitchMode": 0,
    "checkForNewVersion": 0,
    "lastBackupDate": time.strftime("%Y-%m-%d"),
}


def check_requirements():
    missing = [
        tool
        for tool in ["xdotool", "import", "convert", "dbus-run-session"]
        if not shutil.which(tool)
    ]
    if not (shutil.which("Xvfb") or shutil.which("Xephyr")):
        missing.append("Xvfb")
    if missing:
        sys.exit(f"Missing programs: {', '.join(missing)}. See the docstring of {__file__}.")


def find_free_display():
    for number in range(99, 200):
        if not Path(f"/tmp/.X{number}-lock").exists():
            return f":{number}"
    sys.exit("No free X display found")


def start_x_server(display):
    screen = f"{WIDTH + 100}x{HEIGHT + 100}"
    if shutil.which("Xvfb"):
        cmd = ["Xvfb", display, "-screen", "0", f"{screen}x24", "-nolisten", "tcp"]
    else:
        print("Xvfb not found, using Xephyr (opens a window on your screen)")
        cmd = ["Xephyr", display, "-screen", screen, "-ac", "-br", "-noreset"]
    server = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        wait_for(lambda: run_xdotool(display, "getdisplaygeometry"), "X server", timeout=20)
    except SystemExit:
        server.terminate()
        raise
    return server


def run_xdotool(display, *args):
    result = subprocess.run(
        ["xdotool", *args],
        env={**os.environ, "DISPLAY": display},
        capture_output=True,
        text=True,
    )
    return result.stdout.strip() if result.returncode == 0 else None


def wait_for(condition, what, timeout):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if result := condition():
            return result
        time.sleep(0.5)
    sys.exit(f"Timed out waiting for {what}")


def get_locale():
    locales = subprocess.run(["locale", "-a"], capture_output=True, text=True).stdout
    return "en_US.UTF-8" if "en_US.utf8" in locales.split() else "C.UTF-8"


def prepare_home(home):
    (home / ".config" / "gtk-3.0").mkdir(parents=True)
    (home / ".config" / "gtk-3.0" / "settings.ini").write_text(GTK_SETTINGS)
    (home / ".rednotebook").mkdir()
    config = "".join(f"{key}={value}\n" for key, value in CONFIG.items())
    (home / ".rednotebook" / "configuration.cfg").write_text(config)


def start_rednotebook(display, home, journal, log):
    locale = get_locale()
    env = {
        **os.environ,
        "DISPLAY": display,
        "HOME": str(home),
        "XDG_CONFIG_HOME": str(home / ".config"),
        "XDG_DATA_HOME": str(home / ".local" / "share"),
        "XDG_CACHE_HOME": str(home / ".cache"),
        "XDG_STATE_HOME": str(home / ".local" / "state"),
        "LANG": locale,
        "LC_ALL": locale,
        "LANGUAGE": "en",
        "NO_AT_BRIDGE": "1",
        # Without this, the preview is black in virtual X servers.
        "WEBKIT_DISABLE_COMPOSITING_MODE": "1",
    }
    env.pop("WAYLAND_DISPLAY", None)
    cmd = [
        "dbus-run-session",
        "--",
        sys.executable,
        str(REPO / "rednotebook" / "journal.py"),
        "--date",
        DATE,
        str(journal),
    ]
    # Use a new process group to be able to stop the D-Bus services as well.
    return subprocess.Popen(
        cmd, env=env, stdout=log, stderr=subprocess.STDOUT, start_new_session=True
    )


def stop_process_group(process):
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    process.wait()


def find_window(display, app):
    if app.poll() is not None:
        sys.exit("RedNotebook exited unexpectedly")
    return run_xdotool(display, "search", "--onlyvisible", "--name", "^RedNotebook - ")


def get_black_fraction(path):
    cmd = ["convert", str(path), "-fill", "white", "+opaque", "black", "-format", "%[fx:1-mean]"]
    result = subprocess.run([*cmd, "info:"], capture_output=True, text=True, check=True)
    return float(result.stdout)


def capture(display, window, path):
    cmd = ["import", "-display", display, "-window", window]
    # Sometimes, parts of the window are still black when we take the screenshot.
    for _ in range(10):
        subprocess.run([*cmd, "-define", "png:compression-level=9", str(path)], check=True)
        if get_black_fraction(path) < 0.1:
            break
        time.sleep(1)
    else:
        sys.exit(f"{path} has a large black area. Try a longer --delay.")
    if shutil.which("optipng"):
        subprocess.run(["optipng", "-quiet", "-o5", str(path)], check=True)
    print("Wrote", path)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--delay",
        type=float,
        default=3,
        help="seconds to wait for the window contents to render (default: %(default)s)",
    )
    args = parser.parse_args()

    check_requirements()
    display = find_free_display()
    with tempfile.TemporaryDirectory(prefix="rednotebook-screenshots-") as tmp:
        tmp = Path(tmp)
        home = tmp / "home"
        prepare_home(home)
        journal = tmp / "example-journal"
        shutil.copytree(EXAMPLE_JOURNAL, journal)

        server = start_x_server(display)
        log_path = tmp / "rednotebook.log"
        with open(log_path, "w") as log:
            app = start_rednotebook(display, home, journal, log)
            try:
                window = wait_for(
                    lambda: find_window(display, app), "the RedNotebook window", timeout=120
                ).split()[0]
                run_xdotool(display, "windowfocus", "--sync", window)
                # Move the cursor to the start of the entry.
                run_xdotool(display, "key", "ctrl+Home")
                time.sleep(args.delay)
                capture(display, window, OUTPUT_DIR / "rednotebook-edit-mode.png")

                run_xdotool(display, "key", "ctrl+p")
                time.sleep(args.delay)
                capture(display, window, OUTPUT_DIR / "rednotebook-preview-mode.png")
            except BaseException:
                print(f"RedNotebook output:\n{log_path.read_text()}", file=sys.stderr)
                raise
            finally:
                # The journal is a temporary copy, so there is nothing to save.
                stop_process_group(app)
                server.terminate()
                server.wait()


if __name__ == "__main__":
    main()
