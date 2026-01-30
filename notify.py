import subprocess

def notify_windows_burnttoast(person, days_until=None):
    """
    Sends a Windows toast using BurntToast via PowerShell.
    person: a dict-like (sqlite3.Row) with columns: name, relationship, likes, dislikes, notes
    days_until: int or None
    """
    # Prepare fields
    title = f"{person['name']} ({person['relationship'] or 'No relation'})"
    days_text = f"{days_until} day{'s' if days_until != 1 else ''} until birthday" if days_until is not None else ""
    likes = person['likes'] or "No likes"
    dislikes = person['dislikes'] or "No dislikes"

    # Construct 1–3 text lines for BurntToast
    # Make sure nothing is empty; avoid too long content
    line1 = title
    line2 = f"{days_text}"
    line3 = f"Likes: {likes} | Dislikes: {dislikes}"

    # Escape single quotes for PowerShell
    def esc(s):
        return s.replace("'", "''")

    ps_title = esc(line1)
    ps_line2 = esc(line2)
    ps_line3 = esc(line3)

    # Build the PowerShell command
    # You can include up to three -Text strings
    ps_command = (
        "Import-Module BurntToast; "
        f"New-BurntToastNotification -Text '{ps_title}','{ps_line2}','{ps_line3}'"
    )

    subprocess.run(["wsl.exe", "powershell.exe", "-Command", ps_command])

