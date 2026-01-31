import time as t

file_path = "notebook.txt"


def options(userInput):
    global file_path
    if userInput == 1:
        with open(file_path, "r") as file1:
            content = file1.read()
            print(content)
    elif userInput == 2:
        with open(file_path, "a") as file2:
            note = input("Write a new note:")
            file2.write(note + ":::" + t.strftime("%X %x"))
    elif userInput == 3:
        with open(file_path, "w"):
            pass
    elif userInput == 4:
        file_path = input("Give the name of the new file:")
        try:
            open(file_path, "r").close()
        except FileNotFoundError:
            open(file_path, "w").close()
            print("No notebook with that name detected, created one.")


def preCheck():
    try:
        open(file_path, "r").close()
    except FileNotFoundError:
        open(file_path, "w").close()
        print("No default notebook was found, created one.")


def ask_number():
    while True:
        try:
            return int(input("Please select one:"))
        except ValueError:
            print("Invalid input")


def main():
    while True:
        preCheck()
        print("Now using file", file_path)
        print("(1) Read the notebook\n(2) Add note\n(3) Empty the notebook\n(4) Change the notebook\n(5) Quit")
        userInput = ask_number()
        if userInput != 5:
            options(userInput)
        else:
            print("Notebook shutting down, thank you.")
            break


if __name__ == "__main__":
    main()