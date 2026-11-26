class SiteRepository:
    def __init__(self) -> None:
        self._urls: list[str] = []

    def exists(self, url: str) -> bool:
        return url in self._urls

    def add(self, url: str) -> None:
        self._urls.append(url)

    def list_all(self) -> list[str]:
        return list(self._urls)

    def count(self) -> int:
        return len(self._urls)