from dataclasses import dataclass


@dataclass
class Part:
    part_id: int
    created_at: float
    completed_at: float | None = None

    @property
    def lead_time(self) -> float | None:
        if self.completed_at is None:
            return None

        return self.completed_at - self.created_at
