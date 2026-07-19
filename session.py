#!/usr/bin/env python3
import logging
import argparse
import shutil
import sys
import os
from rich.console import Console
console = Console()

def install():
    if os.geteuid() != 0:
        print("Installation requires root")
        sys.exit(1)
    with console.status("Installing JosehPkg"):
        script_dir = os.path.dirname(os.path.abspath(__file__))
        shutil.copytree(script_dir, "/usr/local/lib/josehpkg", dirs_exist_ok=True)
        shutil.copy("/usr/local/lib/josehpkg/session.py", "/usr/local/bin/josehpkg")
        os.chmod("/usr/local/bin/josehpkg", 0o755)
        print("Installed successfully")

def uninstall():
    if os.geteuid() != 0:
        print("Uninstallation requires root")
        sys.exit(1)

    targets = [
        "/usr/local/lib/josehpkg",
        "/usr/local/bin/josehpkg"
    ]

    with console.status("Uninstalling JosehPkg"):
        for target in targets:
            if os.path.exists(target):
                if os.path.isdir(target):
                    shutil.rmtree(target)
                else:
                    os.remove(target)
                print(f"Removed {target}")
            else:
                print(f"Not found, skipping: {target}")

    print("Uninstalled successfully")

#user_command = str(input("Whats your command?\n>> "))
if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Joseh Package Manager Assistent")
    parser.add_argument("--install", action="store_true", help="Install the program in the system and add it into path")
    parser.add_argument("--uninstall", action="store_true", help="Unninstall Joseh")
    parser.add_argument("command", help="The entire command to be sent to the assistent", default=None, nargs="?")
    parser.add_argument("--verbose", help="Activate the verbose", action="store_true")
    parser.add_argument("--debug", help="Activate the debug mode to logging", action="store_true")
    args = parser.parse_args()

    if args.install:
        install()
    
    elif args.unninstall:
        uninstall()

    else:

        script_dir = os.path.dirname(os.path.abspath(__file__))
        if "/usr/local/bin" in script_dir:
            sys.path.append("/usr/local/lib/josehpkg")
        
        from core import backends
        from core.nlp import model
        from core import logging_configuration
        from core.error_handler import JosehPkgError, ProgramNotFound, InvalidCommand, NoNounDetected

        model.init_models()
        logging_configuration.configure_logging()
        main_logger = logging.getLogger("MAIN")
        backend = backends.detect_pm()

        user_command = args.command
        verbose = args.verbose
        debug_mode = args.debug
        valid_command = False

        if not debug_mode:
            logging_configuration.disable_debug_mode()

        try:
            user_intention = model.get_intent(user_command)
            program_name = model.detect_noun_name(user_command)
            program_name = program_name.lower()
            valid_command = True
        except InvalidCommand:
            print("Sorry, but I didn't understand your command. Please try again with other words.")
        except NoNounDetected:
            print("Sorry, but I didn't got the name of the program you're talking about.")
        except JosehPkgError as e:
            print(f"Something went wrong: {e}")

        if valid_command:

            if user_intention == "install":
                print(f"Installing the program {program_name}")
                program_installed = backend.check(program_name)
                if program_installed: print(f"The program {program_name} is already installed")
                else:
                    user_password = input("This command require admin privileges. Please type your system password: ")
                    if not verbose:
                        with console.status(f"Installing the program {program_name}") as status:
                            backend.install(program_name, user_password, verbose)
                    else:
                        backend.install(program_name, user_password)

            elif user_intention == "remove":
                program_installed = backend.check(program_name)
                if not program_installed: print(f"The program {program_name} is not installed")
                else:
                    user_confirmation = str(input(f"Are you sure you want to remove the program {program_name}? (y/n): "))
                    if user_confirmation.lower() == "y":
                        user_password = input("This command require admin privileges. Please type your system password: ")
                        if not verbose:
                            with console.status(f"Removing the program {program_name}") as status:
                                backend.remove(program_name, user_password, verbose)
                        else:
                            backend.remove(program_name, user_password)

            elif user_intention == "search":
                try:
                    print(f"Searching for {program_name} in the system repos")
                    backend.search(program_name)
                except ProgramNotFound as e:
                    pass
                except JosehPkgError as e:
                    pass