import subprocess
import shutil
import logging
from core.error_handler import FlatpakError

flatpak_logger = logging.getLogger("FLAT")

def get_installed_flatpaks(return_list=False):
    flatpak_logger.info("Checking the installed flatpaks...")
    try:
        result = subprocess.run(["flatpak", "list", "--columns=name"], capture_output=True, text=True)
        result = result.stdout.splitlines()
        global installed_flatpaks
        installed_flatpaks = []
        for package in result:
            installed_flatpaks.append(package)
        return installed_flatpaks if return_list else None
    except Exception as e:
        raise FlatpakError(f"Failed to fetch the installed Flatpaks: {e}")

def check_flatpak_installed():
    flatpak_logger.debug("Checking if Flatpak is installed")
    return True if shutil.which("flatpak") else False

def check_flatpak_package_installed(package):
    flatpak_logger.debug("Checking if the package is installed")
    return True if package in installed_flatpaks else False

def direct_flatpak_installation(package):
    flatpak_logger.info(f"Installing the package: {package}")
    try:
        subprocess.run(["flatpak", "install", package], capture_output=True, text=True)
    except Exception as e:
        raise FlatpakError(f"Failed to install the package: {e}")