from core.base import package_template
from subprocess import run
from shutil import which


class ArchBack(package_template):

    def _install_command(self, package: str):
        return ["sudo", "-S", "pacman", "-S", "--noconfirm", package]

    def _remove_command(self, package: str):
        return ["sudo", "-S", "pacman", "-Rns", "--noconfirm", package]

    def _search_command(self, package: str):
        return ["expac", "-S", "%n - %d", package], ["pacman", "-Ssq", package]

    def _check_if_installed(self, package:str):
        return ["pacman", "-Qs", package]

class AptBack(package_template):

    def _install_command(self, package: str):
        return ["sudo", "-S", "apt", "install", "-y", package]

    def _remove_command(self, package: str):
        return ["sudo", "-S", "apt", "remove", "-y", package]

    def _search_command(self, package: str):
        return ["apt-cache", "search", package]
    
    def _check_if_installed(self, package:str):
        return["dpkg", "-s", package]

class SuseBack(package_template):

    def _install_command(self, package:str):
        return ["sudo", "zypper", "in", "-y", package]
    
    def _remove_command(self, package:str):
        return ["sudo", "zypper", "remove", "-y", package]
    
    def _search_command(self, package:str):
        return ["zypper", "search", package]
    
    def _check_if_installed(self, package:str):
        return ["zypper", "se", "-i", package]

def detect_pm():
    if which("pacman"):
        return ArchBack()
    elif which("apt"):
        return AptBack()
    elif which("zypper"):
        return SuseBack()