import os
import sys
from commands import execute_command

def main():
    print("=== Python Mini Terminal ===")
    print("Type 'exit' to quit")

    # Start in current working directory
    cwd = os.getcwd()

    while True:
        try:
            # Show prompt like a shell
            command = input(f"{cwd} $ ").strip()
            
            if not command:
                continue

            if command.lower() in ["exit", "quit"]:
                print("Exiting terminal...")
                break

            cwd, output = execute_command(command, cwd)
            if output:
                print(output)

        except KeyboardInterrupt:
            print("\nUse 'exit' to quit.")
        except EOFError:
            print("\nExiting terminal...")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
