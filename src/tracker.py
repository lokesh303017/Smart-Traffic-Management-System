from __future__ import annotations

from collections import defaultdict
from math import hypot


class CentroidTracker:
    """Lightweight tracking fallback; ByteTrack is used by Ultralytics when available."""

    def __init__(self, max_distance: float = 80.0):
        self.max_distance = max_distance
        self.next_id = 1
        self.objects: dict[int, tuple[float, float]] = {}
        self.history: dict[int, list[tuple[float, float]]] = defaultdict(list)

    @staticmethod
    def center(box: tuple[float, float, float, float]) -> tuple[float, float]:
        x1, y1, x2, y2 = box
        return ((x1 + x2) / 2, (y1 + y2) / 2)

    def update(self, boxes: list[tuple[float, float, float, float]]) -> list[int]:
        if not boxes:
            self.objects = {}
            return []
        positions = [self.center(box) for box in boxes]
        if not self.objects:
            ids = []
            for position in positions:
                ids.append(self.next_id)
                self.objects[self.next_id] = position
                self.history[self.next_id].append(position)
                self.next_id += 1
            return ids
        used: set[int] = set()
        ids: list[int] = []
        for position in positions:
            candidates = [
                (hypot(position[0] - old[0], position[1] - old[1]), track_id)
                for track_id, old in self.objects.items()
                if track_id not in used
            ]
            if candidates:
                distance, track_id = min(candidates)
                if distance <= self.max_distance:
                    used.add(track_id)
                    ids.append(track_id)
                    self.objects[track_id] = position
                    self.history[track_id].append(position)
                    continue
            track_id = self.next_id
            self.next_id += 1
            self.objects[track_id] = position
            self.history[track_id].append(position)
            ids.append(track_id)
        return ids
