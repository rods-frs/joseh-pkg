from core.logging_configuration import configure_logging
from core import flatpak
from testing import flatpakTesting

configure_logging()
flatpak.get_installed_flatpaks()
flatpakTesting.test_installed_flatpak_checker("Discord")