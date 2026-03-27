import sys
import shutil
import subprocess
import os

def main():
    
    
    while True:
        sys.stdout.write("$ ")
        
        command=input()
        try:
          if command=="cd":
            os.chdir(command[1:])
            continue
        except FileNotFoundError:
            print(f"cd: {command[1:]}: No such file or directory")

        if command=="pwd":
         print(os.getcwd())
         continue
            

        if command=='exit':
            break

        elif command.startswith("echo"):
            print(command[5:])

        elif command.startswith("type"):
            arg=command[5:]


            if arg in ['exit','echo','type','pwd']:
                print(f"{arg} is a shell builtin")

            elif shutil.which(arg):
                print(f"{arg} is {shutil.which(arg)}")

            else:
                print(f"{arg}: not found")

        

        else:
            parts=command.split()
            program=parts[0]
            args=parts[1:]

            if (shutil.which(program)):
                subprocess.run([program]+args)
            else:
                print(f"{command}: command not found")
        
       

        


if __name__ == "__main__":
    main()
