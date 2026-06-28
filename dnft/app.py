from textual.app import App
from dnft.client.dnf_client import DNFClient
from dnft.screens.startup import StartupScreen
from dnft.screens.main import MainScreen
from dnft.screens.install import InstallScreen

class DnftApp(App):

    TITLE = "dnft"

    def __init__(self):
        super().__init__()
        self.dnf = DNFClient()

    def on_mount(self) -> None:
        self.push_screen(StartupScreen())

    def switch_to_main(self) -> None:
        self.switch_screen(MainScreen())

    def suspend_and_install(self, package: str) -> None:
        """Drop out of TUI, run sudo dnf install, come back."""
        with self.suspend():
            self.dnf.install(package)