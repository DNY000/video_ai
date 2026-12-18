"""One-time Colab CLI sign-in driven from a non-interactive shell.

Starts `colab sessions` (which triggers the OAuth copy-paste flow), opens the
authorization URL in Chrome, then waits for the code to appear in CODE_FILE
and feeds it to the CLI's prompt.

    python tools/colab_login.py <code_file>
"""
import os
import pathlib
import re
import subprocess
import sys
import threading
import time

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
code_file = pathlib.Path(sys.argv[1])
code_file.unlink(missing_ok=True)

env = {k: v for k, v in os.environ.items() if k not in ("__PYVENV_LAUNCHER__", "PYTHONHOME", "PYTHONPATH", "VIRTUAL_ENV")}
p = subprocess.Popen(["colab", "sessions"], env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                     text=True, encoding="utf-8", errors="replace", bufsize=1)
opened = threading.Event()


def pump():
    buf = ""
    while True:
        ch = p.stdout.read(1)
        if not ch:
            break
        sys.stdout.write(ch)
        sys.stdout.flush()
        buf += ch
        if not opened.is_set():
            m = re.search(r"https://accounts\.google\.com/\S+", buf)
            if m and ch.isspace():
                subprocess.Popen([CHROME, m.group(0).strip()])
                opened.set()
                print("\n[colab_login] opened the sign-in page in Chrome", flush=True)


threading.Thread(target=pump, daemon=True).start()
deadline = time.time() + 900
while time.time() < deadline and p.poll() is None:
    if code_file.exists() and code_file.read_text(encoding="utf-8").strip():
        p.stdin.write(code_file.read_text(encoding="utf-8").strip() + "\n")
        p.stdin.flush()
        code_file.unlink()
        break
    time.sleep(1)
p.wait(timeout=120)
print(f"\n[colab_login] exit={p.returncode}", flush=True)
