from core.base import package_template
from subprocess import run
from shutil import which

class ArchBack(package_template):

    def _install_command(self, package: str):
        return ["sudo", "-S", "pacman", "-S", "--noconfirm", package]

    def _remove_command(self, package: str):
        return ["sudo", "-S", "pacman", "-Rns", "--noconfirm", package]

    def _search_command(self, package: str):
        return ["pacman", "-Ss", package]

    def _check_if_installed(self, package:str):
        return["pacman", "-Q", package]

class AptBack(package_template):

    def _install_command(self, package: str):
        return ["sudo", "-S", "apt", "install", "-y", package]

    def _remove_command(self, package: str):
        return ["sudo", "-S", "apt", "remove", "-y", package]

    def _search_command(self, package: str):
        return ["apt-cache", "search", package]
    
    def _check_if_installed(self, package:str):
        return["dpkg", "-s", package]

def detect_pm():
    if which("pacman"):
        return ArchBack()
    elif which("apt"):
        return AptBack()