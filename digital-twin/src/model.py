"""Minimal topology model with failure / reachability analysis (starter code)."""
from collections import deque


class Topology:
    def __init__(self) -> None:
        self.links: dict[str, set[str]] = {}

    def add_link(self, a: str, b: str) -> None:
        self.links.setdefault(a, set()).add(b)
        self.links.setdefault(b, set()).add(a)

    def reachable(self, src: str, dst: str, failed: set[str] | None = None) -> bool:
        failed = failed or set()
        if src in failed or dst in failed:
            return False
        seen, queue = {src}, deque([src])
        while queue:
            node = queue.popleft()
            if node == dst:
                return True
            for nxt in self.links.get(node, ()):
                if nxt not in seen and nxt not in failed:
                    seen.add(nxt)
                    queue.append(nxt)
        return False

    def impact_of_failure(self, device: str, pairs: list[tuple[str, str]]) -> list[tuple[str, str]]:
        """Return the (src, dst) pairs that lose connectivity if `device` fails."""
        return [
            (s, d)
            for s, d in pairs
            if self.reachable(s, d) and not self.reachable(s, d, failed={device})
        ]
