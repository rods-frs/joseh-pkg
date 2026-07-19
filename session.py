import logging
from core import backends
from core.nlp import model
from core import logging_configuration
from rich.console import Console
console = Console()

model.init_models()
logging_configuration.configure_logging()
main_logger = logging.getLogger("MAIN")
backend = backends.detect_pm()

#flags
debug_mode = False
verbose = False

if not debug_mode:
    logging_configuration.disable_debug_mode()

user_command = str(input("Whats your command?\n>> "))
user_intention = model.get_intent(user_command)
program_name = model.detect_noun_name(user_command)
program_name = program_name.lower()

if user_intention == "install":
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
    backend.search(program_name)
