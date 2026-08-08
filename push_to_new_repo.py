import os
import subprocess
from pathlib import Path

repo_dir = Path(r"c:\Users\Bryon Dawson\Desktop\coding materials\coding\Plant Weather Calendar project")
log_path = repo_dir / "push_to_new_repo.log"

with open(log_path, "w", encoding="utf-8") as log:
    def run(cmd, check=False):
        log.write(f"RUN: {' '.join(cmd)}\n")
        proc = subprocess.run(cmd, cwd=repo_dir, capture_output=True, text=True)
        log.write(f"RETURN: {proc.returncode}\n")
        if proc.stdout:
            log.write("STDOUT:\n" + proc.stdout + "\n")
        if proc.stderr:
            log.write("STDERR:\n" + proc.stderr + "\n")
        log.write("---\n")
        if check and proc.returncode != 0:
            raise SystemExit(proc.returncode)
        return proc

    run(["git", "status", "--short", "--branch"])
    run(["git", "remote", "set-url", "origin", "https://github.com/Bryon70/Plante-Weather-Calander.git"])

    paths = ["node_modules", "npm-cache", "pip", ".venv", ".vscode", ".vs", "electron/Cache"]
    for p in paths:
        proc = run(["git", "ls-files", p])
        if proc.stdout.strip():
            run(["git", "rm", "-r", "--cached", p])

    run(["git", "add", ".gitignore"])
    run(["git", "status", "--short"])
    status = subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=repo_dir, capture_output=True, text=True)
    if status.stdout.strip():
        run(["git", "commit", "-m", "Add .gitignore and remove ignored cache/build files"])
    else:
        log.write("No changes to commit.\n---\n")

    run(["git", "remote", "-v"])
    run(["git", "branch", "-vv"])

    run(["C:\\Program Files\\GitHub CLI\\gh.exe", "repo", "create", "Plante-Weather-Calander", "--public", "--source", ".", "--remote", "origin", "--push", "--confirm"])
    run(["git", "remote", "-v"])
    run(["git", "status", "--short", "--branch"])

print(f"Log written to {log_path}")
