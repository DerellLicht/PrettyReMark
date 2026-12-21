"""Stop a running Windows program by name, but only if it is running.

usage: python tools/stop_app.py dlGrep

The Windows build cannot replace dlGrep.exe while it is running, so the Makefile runs this
before installing.  It looks for NAME.exe with tasklist, and only if it finds one does it stop
it, so a build with the program closed is quiet instead of printing a "process not found"
error.  Always exits 0: failing to stop the program is reported, and the build is left to
fail with its own (clearer) message if the file is really locked.

Claude: the program is first asked to close normally (taskkill without /F, which sends the
window a close request), so it can write its settings and config files on the way out.  Only
if it is still running after WAIT_SECONDS is it force-killed (taskkill /F).
"""
import subprocess
import sys
import time

WAIT_SECONDS = 10.0   # how long to wait for a normal close before forcing it
POLL_SECONDS = 0.25   # how often to look while waiting


def is_running(image):
    """Return True if a process with this image name (for example dlGrep.exe) is running.

    Uses tasklist with a filter, which prints one csv line per matching process, or an
    "INFO: No tasks are running..." message when there is none.  Any problem running tasklist
    (not Windows, command missing) counts as "not running".
    """
    try:
        out = subprocess.run(
            ["tasklist", "/FI", "IMAGENAME eq " + image, "/FO", "CSV", "/NH"],
            capture_output=True, text=True, check=False).stdout
    except OSError:
        return False
    return image.lower() in out.lower()


def taskkill(image, force):
    """Run taskkill on this image name; return True if it reported success.

    Without force, taskkill only sends a close request to the program's windows, so the
    program runs its normal shutdown.  With force (/F) the process is ended immediately.
    """
    cmd = ["taskkill", "/IM", image]
    if force:
        cmd.append("/F")
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    return result.returncode == 0


def wait_until_gone(image):
    """Poll until the program has exited; return True if it did within WAIT_SECONDS."""
    deadline = time.monotonic() + WAIT_SECONDS
    while time.monotonic() < deadline:
        if not is_running(image):
            return True
        time.sleep(POLL_SECONDS)
    return not is_running(image)


def stop(image):
    """Stop the program: normal close first, force-kill only as a fallback.

    Returns "closed" (it exited on its own after the close request), "forced" (it had to be
    killed), or "failed" (it is still running).
    """
    if taskkill(image, force=False) and wait_until_gone(image):
        return "closed"
    # Claude: no close request was accepted (no window, or it ignored it) or it did not exit
    # in time, so fall back to the hard kill.
    taskkill(image, force=True)
    if wait_until_gone(image):
        return "forced"
    return "failed"


def main(argv):
    """Entry point: argv[1] is the program name, with or without .exe."""
    if len(argv) != 2:
        print(__doc__)
        return 0

    image = argv[1] if argv[1].lower().endswith(".exe") else argv[1] + ".exe"
    if not is_running(image):
        print(image + " is not running")
        return 0

    outcome = stop(image)
    if outcome == "closed":
        print("closed " + image)
    elif outcome == "forced":
        print("could not close " + image + " normally, so it was force-stopped")
    else:
        print("could not stop " + image + " (try closing it by hand)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
