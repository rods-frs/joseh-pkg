from abc import ABC, abstractmethod
from subprocess import run

class package_template(ABC):

    def install(self, package:str, user_password:str, verbose:bool):
        try:
            if verbose:
                run(self._install_command(package),input=user_password+"\n", text=True)
            else:
                run(self._install_command(package),input=user_password+"\n", text=True, capture_output=True)
        except Exception as e:
            print(e)

    def remove(self, package:str, user_password:str, verbose:bool):
        try:
            if verbose:
                run(self._remove_command(package), input=user_password+"\n", text=True)
            else:
                run(self._remove_command(package), input=user_password+"\n", text=True, capture_output=True)
        except Exception as e:
            print(e)
    
    def search(self, package:str):
        try:
            run(self._search_command(package))
        except Exception as e:
            pass
    
    def check(self, package:str):
        try:
            result = run(self._check_if_installed(package), capture_output=True)
            result = result.returncode
            return True if not result else False
        except Exception as e:
            print(e)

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