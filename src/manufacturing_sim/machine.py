from enum import Enum

import simpy

from manufacturing_sim.entities import Part

class MachineState(str, Enum):
    IDLE = "idle"
    PROCESSING = "processing"


class Machine:
    # constructor
    def __init__(
        self,
        env: simpy.Environment,
        machine_id: str,
        cycle_time: float
    ):
        if cycle_time <= 0:
            raise ValueError(
                "Cycle time must be greater than zero."
            )

        # setters
        self.env = env
        self.machine_id = machine_id
        self.cycle_time = cycle_time

        self.state = MachineState.IDLE

        self.completed_parts: list[Part] = []
        self.completion_times: list[float] = []

        self.total_processing_time = 0.0

    # getters
    @property
    def parts_completed(self) -> int:
        return len(self.completed_parts)

    def process_part(self, part: Part):
        self.state = MachineState.PROCESSING

        start_time = self.env.now

        print(
            f"[{self.env.now:>3} s] "
            f"{self.machine_id} started part {part.part_id}"
        )

        yield self.env.timeout(self.cycle_time)

        elapsed_time = self.env.now - start_time

        self.total_processing_time += elapsed_time

        self.completed_parts.append(part)
        self.completion_times.append(self.env.now)

        self.state = MachineState.IDLE

        print(
            f"[{self.env.now:>3} s] "
            f"{self.machine_id} completed part {part.part_id}"
        )
