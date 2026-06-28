from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Static, ProgressBar, Button, Header
from textual.containers import Center, Vertical

STAGES = [
    ("Resolving dependencies...", 15),
    ("Downloading packages...", 45),
    ("Verifying packages...", 65),
    ("Running transaction...", 85),
    ("Complete!", 100),
]

class InstallScreen(Screen):

    def __init__(self, package: str) -> None:
        super().__init__()
        self.package = package
        self.current_stage = 0

    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical():
            with Center():
                yield Static(f"Installing [bold]{self.package}[/bold]", id="title")
                yield Static("", id="stage_label")
                yield ProgressBar(total=100, id="progress", show_eta=False)
                yield Static("", id="result")
                yield Button("Back", id="back", variant="default")

    def on_mount(self) -> None:
        self.query_one("#back", Button).display = False
        # suspend TUI so sudo can use the real terminal
        self.app.suspend_and_install(self.package)

    def advance_stage(self, stage_index: int) -> None:
        label, progress = STAGES[stage_index]
        self.query_one("#stage_label", Static).update(label)
        self.query_one("#progress", ProgressBar).advance(
            progress - (STAGES[stage_index - 1][1] if stage_index > 0 else 0)
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "back":
            self.app.pop_screen()

    CSS = """
    #title {
        content-align: center middle;
        text-style: bold;
        margin: 2 0 1 0;
    }
    #stage_label {
        content-align: center middle;
        color: $text-muted;
        margin-bottom: 1;
    }
    ProgressBar {
        margin: 1 4;
    }
    #result {
        content-align: center middle;
        margin-top: 1;
    }
    """