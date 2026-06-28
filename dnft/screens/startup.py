from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Static, LoadingIndicator
from textual.containers import Center, Middle
from textual.worker import Worker, get_current_worker

class StartupScreen(Screen):

    def compose(self) -> ComposeResult:
        with Middle():
            with Center():
                yield Static("dnft", id="logo")
                yield Static("Syncing package repositories...", id="status")
                yield LoadingIndicator()

    def on_mount(self) -> None:
        self.run_worker(self.sync_repos, exclusive=True, thread=True)

    def sync_repos(self) -> None:
        worker = get_current_worker()
        success = self.app.dnf.makecache()
        if not worker.is_cancelled:
            # switch to main screen when done
            self.app.call_from_thread(self.app.switch_to_main)

    CSS = """
    #logo {
        text-style: bold;
        color: $accent;
        content-align: center middle;
        margin-bottom: 1;
    }
    #status {
        content-align: center middle;
        color: $text-muted;
    }
    """