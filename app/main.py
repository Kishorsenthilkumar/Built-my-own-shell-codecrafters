import sys
import shutil
import subprocess
import os
from pathlib import Path
import shlex
import readline

paths=os.getenv("PATH","")


BUILTINS=["echo","cd","exit","type","pwd"]
AUTO_COMPLETEARRAY=BUILTINS.copy()

directories=paths.split(":")

for directory in directories:
    if not os.path.isdir(directory):
        continue
    for file in os.listdir(directory):
        full_path=os.path.join(directory,file)

        if os.path.isfile(full_path) and os.access(full_path,os.X_OK):
            AUTO_COMPLETEARRAY.append(file)



def _completer(text, state):
    line = readline.get_line_buffer()
    begidx = readline.get_begidx()
    prefix = line[:begidx]
    parts = prefix.split()

    if len(parts) <= 1 and not prefix.endswith(" "):
        matches = [
            c + " "
            for c in sorted(set(AUTO_COMPLETEARRAY))
            if c.startswith(text)
        ]
    else:
        matches = [
            name + " "
            for name in sorted(
                {p.name for p in Path.cwd().iterdir() if p.name.startswith(text)}
            )
        ]
    matches.append(None)
    return matches[state]


readline.set_completer(_completer)
readline.set_completer_delims(readline.get_completer_delims().replace("-", ""))
readline.parse_and_bind("tab: complete")

def find_executable(program):
    for directory in os.getenv("PATH","").split(os.pathsep):
        full_path = os.path.join(directory, program)

        if os.path.isfile(full_path) and os.access(full_path,os.X_OK):
            return full_path
    return None

def main():
    while True:
        
        command = input("$ ")
        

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

        path=find_executable(program)

        if path:
            try:
                subprocess.run([path]+args,stdout=sys.stdout,stderr=sys.stderr)
            except Exception:
                print(f"{program}: command not found")
        else:
            print(f"{program}: command not found")

        
       

        


if __name__ == "__main__":
    main()
