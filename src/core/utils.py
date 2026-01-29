import subprocess
import socket
import time

# Persistent PowerShell process
ps = subprocess.Popen(
    ["powershell", "-NoLogo", "-NoExit", "-Command", "-"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    stdin=subprocess.PIPE,
    text=True,
    bufsize=1,
    creationflags=subprocess.CREATE_NO_WINDOW,
)

def execute_cmd(cmd):
    """
    Executes a command via the persistent PowerShell process.
    """
    marker = "__CMD_DONE__"
    wrapped = f"""
    try {{
        {cmd}
    }} catch {{
        Write-Output "$($_.Exception.Message)"
    }}
    """
    try:
        ps.stdin.write(wrapped + "\n")
        ps.stdin.write(f'Write-Output "{marker}"\n')
        ps.stdin.flush()
    except Exception as e:
        return f"Error executing command: {e}"

    output = []
    try:
        for line in ps.stdout:
            if marker in line:
                break
            output.append(line.rstrip())
    except Exception as e:
        return f"Error reading output: {e}"

    return "\n".join(output)

def check_internet(host="8.8.8.8", port=53, timeout=3):
    """Check if internet is available"""
    try:
        socket.create_connection((host, port), timeout=timeout)
        return True
    except OSError:
        return False

def wait_for_internet(interval=5):
    """Blocks until internet is available."""
    while not check_internet():
        print(f"No internet connection. Retrying in {interval} seconds...")
        time.sleep(interval)
    print("Internet available.")
