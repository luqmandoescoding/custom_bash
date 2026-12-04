import random
import time
from abc import ABC, abstractmethod, abstractproperty
from pathlib import Path
import os

# Testing Github

# Pseudocode:
# Command parser and arguments fetch
# Commands registry
# Application class gets the command ot run form the registry and rusn it
# An abstract command
# Implementations of those commands

# Intro
print(""" Hey, welcome to my brand new fresh command prompt. Here you can easily manage your files and folders with 
easy commands without wasting time.😁""")

print(""" Important Guidelines 
Basic Commands : ls, cd dir and other commands coming soon (I am lazy that's why 😂).""")


class ArgumentParser:
    def __init__(self, input_string):
        self.command_key = None
        self.arguments = []
        if input_string == "":
            print("The field is empty.")
            return
        self.input_string = input_string
        com_set = self.input_string.split()
        self.command_key = com_set[0]
        del (com_set[0])
        self.arguments = com_set


class CommandRegistry:
    # This class know which command keys relate to which command class. And then builds the class of that command and returns the instance.

    @staticmethod
    def make_command(command, arguments):
        if command == "ls":
            return LsCommand()
        if command == "cd":
            return CdCommand(arguments)
        if command == "mkdir":
            return MkdirCommand(arguments)
        if command == "touch":
            return TouchCommand(arguments)
        if command == "rm":
            return RmCommand(arguments)
        return None


class AbstractCommand(ABC):
    @abstractmethod
    def validate(self):
        # Validate the arguments here.
        pass

    @abstractmethod
    def run(self):
        # Run the command here
        pass


class CdCommand(AbstractCommand):
    def __init__(self, arguments):
        self.arguments = arguments

    def run(self):
        if self.arguments[0] == "..":
            if str(app.current_path) == app.def_path:
                print(f"This environment is limited to: {app.def_path}")
                return

            app.current_path = app.current_path.parent
            print(app.current_path)
            print(f"Currently in: {app.current_path}")
            return

        self.arguments = "".join(self.arguments)
        new_path = app.current_path / self.arguments
        print(new_path)

        if not new_path.exists():
            print("This folder does not exists.")
            return
        if not new_path.is_dir():
            print("This is not a directory.")
            return

        app.current_path = new_path
        print(f"Currently in: {app.current_path}")

    def validate(self):
        if len(self.arguments) == 0:
            print("Enter an argument.")
            return False
        if len(self.arguments) != 1:
            print("Invalid number of arguments.")
            return False
        return True


class MkdirCommand(AbstractCommand):
    def __init__(self, arguments):
        self.arguments = arguments

    def run(self):
        self.arguments = "".join(self.arguments)
        ntp = str(app.current_path) + f"\\{self.arguments}"
        if os.path.exists(ntp):
            print("Sorry the folder already exists.")
            return
        os.mkdir(ntp)
        print(f"Folder with the name: {self.arguments} created successfully.")

    def validate(self):
        if len(self.arguments) == 0:
            print("Enter an argument.")
            return False
        if len(self.arguments) != 1:
            print("Invalid number of arguments.")
            return False
        return True


class TouchCommand(AbstractCommand):
    def __init__(self, argument):
        self.argument = argument
        print(self.argument)

    def run(self):
        self.argument = "".join(self.argument)
        ntp = str(app.current_path) + f"\\{self.argument}"
        print(ntp)
        if os.path.exists(ntp):
            print(f"Sorry the folder {self.argument} already exists.")
            return
        with open(os.path.join(ntp), "w") as file:
            pass
        print(f"Folder with the name: {self.argument} created successfully.")

    def validate(self):
        if len(self.argument) == 0:
            print("Enter an argument.")
            return False

        if len(self.argument) != 1:
            print("Invalid number of arguments.")
            return False
        return True


class RmCommand(AbstractCommand):
    def __init__(self, argument):
        self.argument = argument

    def run(self):
        self.argument = "".join(self.argument)
        ntp = str(app.current_path) + f"\\{self.argument}"

        if not os.path.exists(ntp):
            print(f"Sorry but the folder/file with that name \"{self.argument}\" doesn't exists.")
            return
        if os.path.isfile(ntp):
            print("Deleted successfully.")
            os.remove(ntp)
            return

        if os.listdir(ntp):
            print("This directory contains item. You can't delete it.")
            return
        os.rmdir(ntp)

    def validate(self):
        if len(self.argument) == 0:
            print("Enter an argument.")
            return False

        if len(self.argument) != 1:
            print("Invalid number of arguments.")
            return False
        return True


class LsCommand(AbstractCommand):

    def run(self):
        for child in app.current_path.iterdir():
            if child.is_dir():
                print(f"[Folder] {child}")
            elif child.is_file():
                print(f"[file] {child}")

    def validate(self):
        print("Passed")
        return True


class Application:
    def __init__(self, path):
        self.current_path = Path(path)
        self.def_path = path
        self.allowed_commands = ["ls", "cd", "mkdir", "touch", "rm"]

    def run(self):
        while True:
            in_input = input(f"{self.current_path}: ").lower()
            a_p = ArgumentParser(in_input)
            if a_p.command_key is None:
                continue
            c = CommandRegistry.make_command(a_p.command_key, a_p.arguments)

            if c is None:
                print("This command is not available.")

            if c is not None:
                if c.validate():
                    c.run()


app = Application("C:\\Users\\ww\\Desktop\\Python-learning\\CLI program\\disk")
app.run()

