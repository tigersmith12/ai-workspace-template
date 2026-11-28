"""Dependency-free helpers for stable visual-threshold decisions."""
from __future__ import annotations

import math
from collections.abc import Sequence


def normalized_region(
    width: int,
    height: int,
    fractions: Sequence[float],
) -> tuple[int, int, int, int]:
    """Convert (left, top, right, bottom) fractions to half-open pixel bounds."""
    if not isinstance(width, int) or not isinstance(height, int) or width <= 0 or height <= 0:
        raise ValueError('width and height must be positive integers')
    if len(fractions) != 4:
        raise ValueError('region must contain left, top, right, bottom')
    left, top, right, bottom = (float(value) for value in fractions)
    if not all(math.isfinite(value) for value in (left, top, right, bottom)):
        raise ValueError('region fractions must be finite')
    if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1):
        raise ValueError('region must satisfy 0 <= left < right <= 1 and 0 <= top < bottom <= 1')

    x1, y1 = math.floor(width * left), math.floor(height * top)
    x2, y2 = math.ceil(width * right), math.ceil(height * bottom)
    return x1, y1, min(width, x2), min(height, y2)


class PresenceDebouncer:
    """Require consecutive high/low scores to avoid flickering state changes."""

    def __init__(
        self,
        threshold: float,
        clear_threshold: float,
        *,
        on_frames: int = 2,
        off_frames: int = 3,
    ) -> None:
        if not (0 <= clear_threshold < threshold <= 1):
            raise ValueError('thresholds must satisfy 0 <= clear_threshold < threshold <= 1')
        if not isinstance(on_frames, int) or not isinstance(off_frames, int) or on_frames < 1 or off_frames < 1:
            raise ValueError('frame counts must be positive integers')
        self.threshold = threshold
        self.clear_threshold = clear_threshold
        self.on_frames = on_frames
        self.off_frames = off_frames
        self.active = False
        self._hits = 0
        self._misses = 0

    def update(self, score: float) -> str | None:
        if not math.isfinite(score) or not 0 <= score <= 1:
            raise ValueError('score must be finite and between zero and one')

        self._hits = self._hits + 1 if score >= self.threshold else 0
        self._misses = self._misses + 1 if score < self.clear_threshold else 0
        if not self.active and self._hits >= self.on_frames:
            self.active = True
            self._hits = self._misses = 0
            return 'appeared'
        if self.active and self._misses >= self.off_frames:
            self.active = False
            self._hits = self._misses = 0
            return 'disappeared'
        return None
