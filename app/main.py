import sys
import shutil

def main():
    # TODO: Uncomment the code below to pass the first stage
    
    
    while True:
        sys.stdout.write("$ ")
        
        command=input()

        if command=='exit':
            break

        elif command.startswith("echo"):
            print(command[5:])

        elif command.startswith("type"):
            arg=command[5:]


            if arg in ['exit','echo','type']:
                print(f"{arg} is a shell builtin")

            elif shutil.which(arg):
                print(f"{arg} is {shutil.which(arg)}")

            else:
                print(f"{arg}: not found")
        else:
            print(f"{command}: command not found")

        


if __name__ == "__main__":
    main()
