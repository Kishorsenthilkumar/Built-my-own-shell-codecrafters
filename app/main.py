import sys
import shutil
import subprocess
import os
from pathlib import Path
import shlex

def main():
    while True:
        sys.stdout.write("$ ")
        command = input()

        parts = shlex.split(command) #handles quotes and escape character correctly - for shell behaviour
        if not parts:
            continue
        program = parts[0]
        args = parts[1:]

        if ">" in args or "1>" in args or "2>" in args or "2>>" in args or ">>" in args or "1>>" in args:
            os.system(command)
            continue

        if program == "cd":
            if not args:
                continue
            path = args[0]

            if path.startswith("~"):
                path=os.path.expanduser(path)
            if path.startswith("."):
                path=Path(path).resolve()
            else:
                path=Path(path).expanduser().resolve()
            try:
                os.chdir(path)
            except FileNotFoundError:
                print(f"cd: {path}: No such file or directory")
            continue

        if command == "pwd":
            print(os.getcwd())
            continue

        if command == 'exit':
            break

        elif command.startswith("echo"):
            print(" ".join(args))
            continue

        elif command.startswith("type"):
            arg = command[5:]

            if arg in ['exit', 'echo', 'type', 'pwd']:
                print(f"{arg} is a shell builtin")
            elif shutil.which(arg):
                print(f"{arg} is {shutil.which(arg)}")
            else:
                print(f"{arg}: not found")
            continue

        try:
            subprocess.run([program] + args, stdout=sys.stdout, stderr=sys.stderr)
        except FileNotFoundError:
            print(f"{program}: command not found")

        
       

        


if __name__ == "__main__":
    main()
