from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Static, ListView, ListItem, Header, Footer
from textual.containers import Vertical
from textual.worker import get_current_worker

from dnft.components.search_bar import SearchBar
from dnft.client.dnf_client import Package

class MainScreen(Screen):

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with Vertical():
            yield SearchBar(placeholder="Search packages...", id="search")
            yield Static("Type to search", id="hint")
            yield ListView(id="results")
        yield Footer()

    def on_search_bar_search_changed(self, event: SearchBar.SearchChanged) -> None:
        query = event.query
        if len(query) < 2:
            self.query_one("#results", ListView).clear()
            self.query_one("#hint", Static).update("Type at least 2 characters")
            return
        self.query_one("#hint", Static).update(f"Searching for '{query}'...")
        self.run_worker(
            lambda: self.app.dnf.search(query),
            exclusive=True,
            thread=True,
            name="search"
        )

    def on_worker_state_changed(self, event) -> None:
        if event.worker.name == "search" and event.worker.is_finished:
            packages: list[Package] = event.worker.result
            list_view = self.query_one("#results", ListView)
            list_view.clear()
            if not packages:
                self.query_one("#hint", Static).update("No results found")
                return
            self.query_one("#hint", Static).update(f"{len(packages)} packages found")
            for pkg in packages:
                list_view.append(ListItem(
                    Static(f"[bold]{pkg.name}[/bold]  {pkg.summary}"),
                    name=pkg.name
                ))

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        package_name = event.item.name
        self.app.push_screen("install", {"package": package_name})

    CSS = """
    #search {
        margin: 1 2;
    }
    #hint {
        margin: 0 2;
        color: $text-muted;
    }
    #results {
        margin: 1 2;
        height: 1fr;
    }
    """