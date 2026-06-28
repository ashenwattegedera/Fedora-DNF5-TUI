from textual.widgets import Input
from textual.message import Message

class SearchBar(Input):

    class SearchChanged(Message):
        def __init__(self, query: str) -> None:
            super().__init__()
            self.query = query

    _debounce_timer = None

    def on_input_changed(self, event: Input.Changed) -> None:
        event.stop()
        if self._debounce_timer is not None:
            self._debounce_timer.stop()
        self._debounce_timer = self.set_timer(
            0.3,
            lambda: self.post_message(self.SearchChanged(event.value.strip()))
        )