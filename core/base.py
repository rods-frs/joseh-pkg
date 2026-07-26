from abc import ABC, abstractmethod
from subprocess import run
from core.error_handler import BackendError, ProgramNotFound
import logging
backend_logger = logging.getLogger("BE")

class package_template(ABC):

    def install(self, package:str, user_password:str, verbose:bool):
        try:
            backend_logger.debug("Running remove command")
            if verbose:
                run(self._install_command(package),input=user_password+"\n", text=True, )
                print(f"Program {package} installed!")
            else:
                run(self._install_command(package),input=user_password+"\n", text=True, capture_output=True)
                print(f"Program {package} installed!")
        except Exception as e:
            raise BackendError(f"Error while installing {package}: {e}")

    def remove(self, package:str, user_password:str, verbose:bool):
        try:
            backend_logger.debug("Running remove command")
            if verbose:
                run(self._remove_command(package), input=user_password+"\n", text=True)
                print(f"Program {package} removed!")
            else:
                run(self._remove_command(package), input=user_password+"\n", text=True, capture_output=True)
                print(f"Program {package} removed!")
        except Exception as e:
             raise BackendError(f"Error while removing {package}: {e}")
    
    def search(self, package:str):
        try:
            main_command, secondary_command = self._search_command(package)

            backend_logger.debug("Running direct pacman search")
            secondary_results = run(secondary_command, capture_output=True, text=True) # gets the name of the result programs to pass to the expac. Without this, if there's no exact match, expac will return a raw result
            secondary_results = secondary_results.stdout.splitlines()

            if len(secondary_results) <= 0:
                raise ProgramNotFound(f"The program {package} was not found in the system repos.")

            backend_logger.debug("Running the expac search with results from pacman")
            final_results = run(main_command + secondary_results, capture_output=True, text=True)
            final_results = final_results.stdout.splitlines()

            line_index = 0
            print("Here's what I found, with name and description:")
            for lines in final_results.items():
                line_index += 1
                if line_index <= 5:
                    print(lines)
                else:
                    break
        except ProgramNotFound:
            raise
        except Exception as e:
             raise BackendError(f"Error while searching for {package}: {e}")
    
    def check(self, package:str):
        try:
            result = run(self._check_if_installed(package), capture_output=True)
            result = result.returncode
            return True if not result else False
        except Exception as e:
             raise BackendError(f"Error while checking if {package} is installed: {e}")

    @abstractmethod
    def _install_command(self, package:str):
        pass
    
    @abstractmethod
    def _remove_command(self, package:str):
        pass

    @abstractmethod
    def _search_command(self, package:str):
        pass

    @abstractmethod
    def _check_if_installed(self, package:str):
        pass