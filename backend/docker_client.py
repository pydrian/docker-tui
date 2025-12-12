from typing import Any, List

import docker
from docker.errors import DockerException
from docker.models.containers import Container


class DockerClient:
    def __init__(self) -> None:
        try:
            self._client = docker.from_env()
        except DockerException as e:
            print(f"Error initializing Docker client: {e}")
            raise

    def list_containers(self, all: bool = True) -> List[Any]:
        # returns a list of Container objects from docker SDK
        return self._client.containers.list(all=all)

    def get_container(self, container_id: str) -> Container:
        return self._client.containers.get(container_id)

    def start(self, container_id: str) -> None:
        c = self.get_container(container_id)
        c.start()

    def stop(self, container_id: str) -> None:
        c = self.get_container(container_id)
        c.stop()

    def pause(self, container_id: str) -> None:
        c = self.get_container(container_id)
        c.pause()

    def remove(self, container_id: str, force: bool = True) -> None:
        c = self.get_container(container_id)
        c.remove(force=force)
