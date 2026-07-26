from core.logging_configuration import configure_logging
from core import flatpak

configure_logging()

def test_installed_flatpak_list():
    list = flatpak.get_installed_flatpaks(True)
    for item in list:
        print(item)

def test_installed_flatpak_checker(package):
    result = flatpak.check_flatpak_package_installed(package)
    print(result)