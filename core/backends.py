from core.base import package_template
from subprocess import run
from shutil import which

class ArchBack(package_template):

    def install(self, package: str):
        run(["sudo", "pacman", "-S", "--noconfirm", package])

    def remove(self, package: str):
        run(["sudo", "pacman", "-Rns", package])

    def search(self, package: str):
        run(["pacman", "-Ss", package])

class AptBack(package_template):

    def install(self, package: str):
        run(["sudo", "apt", "install", "-y", package])

    def remove(self, package: str):
        run(["sudo", "apt", "remove", "-y", package])

    def search(self, package: str):
        run(["apt-cache", "search", package])

def detect_pm():
    if which("pacman"):
        return ArchBack()
    elif which("apt"):
        return AptBack()