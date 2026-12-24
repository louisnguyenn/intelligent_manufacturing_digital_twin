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

@dataclass(frozen=True)
class OperationRecord:
    machine_id: str
    part_id: int
    start_time: float
    end_time: float

    @property
    def duration(self) -> float:
        return self.end_time - self.start_time

@dataclass(frozen=True)
class MachineEvent:
    machine_id: str
    timestamp: float
    previous_state: str | None
    new_state: str
    