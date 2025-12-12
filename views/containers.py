from typing import Any

from docker.models.containers import Container
from textual.screen import Screen
from textual.widgets import DataTable, Footer, Header

from backend.docker_client import DockerClient


def convert_to_row(container: Container) -> tuple[Any, Any, Any, Any, Any, Any]:
    labels = getattr(container, "labels", {}) or {}
    project = labels.get("com.docker.compose.project", "")
    service = labels.get("com.docker.compose.service", "")
    image = (
        container.image.tags[0]
        if (container.image and container.image.tags)
        else "<none>"
    )

    return (
        container.name,
        project,
        service,
        container.status,
        image,
        container.short_id,
    )


class ContainersScreen(Screen):
    BINDINGS = [
        ("r", "refresh", "Refresh"),
        ("q", "quit", "Quit"),
    ]

    def __init__(self):
        super().__init__()
        self.dclient = DockerClient()

    def compose(self):
        yield Header(show_clock=True)
        yield DataTable(id="container_table")
        yield Footer(compact=True)

    async def on_mount(self) -> None:
        table: DataTable[Any] = self.query_one("#container_table", DataTable)
        table.add_columns(
            "Name", "Project", "Service", "Status", "Image", "ID", "Actions"
        )

        # refresh periodically
        self.set_interval(1, self.action_refresh)
        await self.action_refresh()

    async def action_refresh(self) -> None:
        # run blocking docker calls in a thread to avoid blocking the event loop
        worker = self.app.run_worker(self.dclient.list_containers, thread=True)
        containers = await worker.wait()

        table: DataTable[Any] = self.query_one("#container_table", DataTable)
        table.clear()

        for c in containers:
            row = convert_to_row(c)
            table.add_row(*row)
