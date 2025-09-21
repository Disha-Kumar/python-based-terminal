import os
import shutil

def execute_command(command, cwd):
    parts = command.split()
    cmd = parts[0]
    args = parts[1:]

    if cmd == "pwd":
        return cwd, cwd

    elif cmd == "ls":
        try:
            items = os.listdir(cwd)
            return cwd, "\n".join(items) if items else "(empty)"
        except FileNotFoundError:
            return cwd, "Directory not found"

    elif cmd == "cd":
        if not args:
            return cwd, "Usage: cd <directory>"
        new_path = os.path.abspath(os.path.join(cwd, args[0]))
        if os.path.isdir(new_path):
            return new_path, ""
        else:
            return cwd, f"No such directory: {args[0]}"

    elif cmd == "mkdir":
        if not args:
            return cwd, "Usage: mkdir <foldername>"
        path = os.path.join(cwd, args[0])
        try:
            os.mkdir(path)
            return cwd, f"Folder '{args[0]}' created"
        except FileExistsError:
            return cwd, f"Folder '{args[0]}' already exists"

    elif cmd == "rm":
        if not args:
            return cwd, "Usage: rm <file/folder>"
        path = os.path.join(cwd, args[0])
        if os.path.isfile(path):
            os.remove(path)
            return cwd, f"File '{args[0]}' removed"
        elif os.path.isdir(path):
            shutil.rmtree(path)
            return cwd, f"Folder '{args[0]}' removed"
        else:
            return cwd, f"No such file/folder: {args[0]}"

    else:
        return cwd, f"Command not found: {cmd}"
