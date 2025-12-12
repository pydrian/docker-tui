# Application entrypoint

from textual.app import App

from views.containers import ContainersScreen


class DockerTUI(App):
    CSS_PATH = "assets/styles.css"
    TITLE = "Docker TUI"
    SUB_TITLE = "Local Docker Manager"

    async def on_mount(self) -> None:
        await self.push_screen(ContainersScreen())


if __name__ == "__main__":
    DockerTUI().run()
