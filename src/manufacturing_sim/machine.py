from enum import Enum

import simpy

from manufacturing_sim.entities import Part, OperationRecord, MachineEvent
from manufacturing_sim.processing_time import (
    ProcessingTimeModel
)

class MachineState(str, Enum):
    IDLE = "idle"
    PROCESSING = "processing"
    BLOCKED = "blocked"
    STARVED = "starved"

class Machine:
    # constructor
    def __init__(
        self,
        env: simpy.Environment,
        machine_id: str,
        cycle_time: float,
        verbose=True,
        cycle_time_cv=0.0,
        seed=None
    ):
        if cycle_time <= 0:
            raise ValueError(
                "Cycle time must be greater than zero."
            )

        # setters
        self.env = env
        self.machine_id = machine_id
        self.cycle_time = cycle_time

        self.state = MachineState.IDLE  # initialize state
        self.state_started_at = env.now

        self.state_durations = {
            state: 0.0
            for state in MachineState
        }

        self.event_history: list[MachineEvent] = []
        self.event_history.append(
            MachineEvent(
                machine_id=self.machine_id,
                timestamp=self.env.now,
                previous_state=None,
                new_state=self.state.value
            )
        )

        self.completed_parts: list[Part] = []
        self.completion_times: list[float] = []

        self.total_processing_time = 0.0

        self.processing_started_at: float | None = None

        self.operation_history: list[OperationRecord] = []

        self.verbose = verbose # disables/enables console output

        self.processing_time_model = ProcessingTimeModel(
            mean=cycle_time,
            coefficient_of_variation=cycle_time_cv,
            seed=seed
        )

    @property
    def parts_completed(self) -> int:
        return len(self.completed_parts)

    def process_part(self, part: Part):
        self.set_state(MachineState.PROCESSING)

        start_time = self.env.now
        self.processing_started_at = start_time

        # operation start print statement
        if self.verbose:
            print(
                f"[{self.env.now:>3} s] "
                f"{self.machine_id} started part "
                f"{part.part_id}"
            )

        processing_duration = (
            self.processing_time_model.sample()
        )

        yield self.env.timeout(processing_duration)

        record = OperationRecord(
            machine_id=self.machine_id,
            part_id=part.part_id,
            start_time=start_time,
            end_time=self.env.now
        )

        self.operation_history.append(record)

        elapsed_time = self.env.now - start_time
        self.processing_started_at = None

        self.total_processing_time += elapsed_time

        self.completed_parts.append(part)
        self.completion_times.append(self.env.now)

        self.set_state(MachineState.IDLE)

        # operation completion print statement
        if self.verbose:
            print(
                f"[{self.env.now:>3} s] "
                f"{self.machine_id} completed part "
                f"{part.part_id}"
            )

    # calculate machine utilization
    def utilization(self, duration: float) -> float:
        if duration < 0:
            raise ValueError(
                "Duration cannot be negative."
            )

        if duration == 0:
            return 0.0

        durations = self.get_state_durations(
            duration
        )

        processing_time = durations[
            MachineState.PROCESSING
        ]

        return processing_time / duration * 100

    # setting machine state
    def set_state(self, new_state: MachineState):
        if new_state == self.state:
            return

        # record machine event
        event = MachineEvent(
            machine_id=self.machine_id,
            timestamp=self.env.now,
            previous_state=self.state.value,
            new_state=new_state.value
        )

        self.event_history.append(event)

        elasped_time = (self.env.now - self.state_started_at)

        self.state_durations[self.state] += (elasped_time)

        self.state = new_state
        self.state_started_at = self.env.now

    # the time of machine has been in its state
    def get_state_durations(self, duration: float):
        durations = self.state_durations.copy()

        elapsed_time = (
            duration - self.state_started_at
        )

        durations[self.state] += elapsed_time

        return durations
