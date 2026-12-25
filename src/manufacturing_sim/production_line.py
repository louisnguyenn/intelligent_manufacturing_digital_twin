from itertools import count

import simpy
import random

from manufacturing_sim.entities import Part
from manufacturing_sim.machine import (
    Machine,
    MachineState
)
from manufacturing_sim.export import export_operations, export_machine_events, export_state_intervals

# define resuable material transfer process
def transfer_part(env, machine, buffer, part):
    put_event = buffer.put(part)

    # if space is available, the event can trigger. if not, it remains pending and puts the machine to blocked
    if not put_event.triggered:
        machine.set_state(MachineState.BLOCKED)

    yield put_event

    machine.set_state(MachineState.IDLE)

# first/source station
def source_station(
    env,
    machine,
    output_buffer,
    duration,
    part_ids,
    created_parts
):
    while env.now < duration:
        part = Part(
            part_id=next(part_ids),
            created_at=env.now
        )
        created_parts.append(part) # track created part

        yield env.process(
            machine.process_part(part)
        )

        yield env.process(
            transfer_part(
                env,
                machine,
                output_buffer,
                part
            )
        )

# downstream manufacturing station
def downstream_station(
    env,
    machine,
    input_buffer,
    output_buffer,
    duration,
    finished_parts
):
    while env.now < duration:
        get_event = input_buffer.get()

        # set machine state to starved if no material is available
        if not get_event.triggered:
            machine.set_state(
                MachineState.STARVED
            )

        part = yield get_event

        machine.set_state(MachineState.IDLE)

        # if still within duration, transfer part into next station
        if env.now >= duration:
            yield input_buffer.put(part)
            return

        yield env.process(
            machine.process_part(part)
        )

        # transfer part if there is a part in the buffer
        if output_buffer is not None:
            yield env.process(
                transfer_part(
                    env,
                    machine,
                    output_buffer,
                    part
                )
            )

        else:
            part.completed_at = env.now
            finished_parts.append(part)

# simulate line
def simulate(duration, buffer_capacity=2, cycle_times=(25, 35, 20, 15), verbose=True, cycle_time_cv=0.0, seed=None):
    if len(cycle_times) != 4:
        raise ValueError(
            "Exactly four cycle times are required"
        )

    if buffer_capacity <= 0:
        raise ValueError(
            "Buffer capacity must be greater than zero."
        )
    
    if duration < 0:
        raise ValueError(
            "Simulation duration cannot be negative."
        )

    env = simpy.Environment()

    part_ids = count(1)

    created_parts = []
    finished_parts = [] # contains entities that completed all four manufacturing operations

    seed_generator = random.Random(seed)

    # generate seeded random streams for each machine
    machine_seeds = [seed_generator.randrange(2**32) for _ in range(4)]

    # instantiate machines
    cnc_1 = Machine(
        env, "CNC-01", cycle_times[0],
        verbose=verbose,
        cycle_time_cv=cycle_time_cv,
        seed=machine_seeds[0]
    )

    cnc_2 = Machine(
        env, "CNC-02", cycle_times[1],
        verbose=verbose,
        cycle_time_cv=cycle_time_cv,
        seed=machine_seeds[1]
    )

    washer = Machine(
        env, "WASH-01", cycle_times[2],
        verbose=verbose,
        cycle_time_cv=cycle_time_cv,
        seed=machine_seeds[2]
    )

    inspection = Machine(
        env, "QC-01", cycle_times[3],
        verbose=verbose,
        cycle_time_cv=cycle_time_cv,
        seed=machine_seeds[3]
    )

    machines = [
        cnc_1,
        cnc_2,
        washer,
        inspection
    ]

    # create buffers (FIFO material buffers)
    buffer_a = simpy.Store(
        env, capacity=buffer_capacity
    )

    buffer_b = simpy.Store(
        env, capacity=buffer_capacity
    )

    buffer_c = simpy.Store(
        env, capacity=buffer_capacity
    )

    # register first machine
    env.process(
        source_station(
            env,
            cnc_1,
            buffer_a,
            duration,
            part_ids,
            created_parts
        )
    )

    # secondary machining
    env.process(
        downstream_station(
            env,
            cnc_2,
            buffer_a,
            buffer_b,
            duration,
            finished_parts
        )
    )

    # washing
    env.process(
        downstream_station(
            env,
            washer,
            buffer_b,
            buffer_c,
            duration,
            finished_parts
        )
    )

    # quality inspection
    env.process(
        downstream_station(
            env,
            inspection,
            buffer_c,
            None,
            duration,
            finished_parts
        )
    )

    while env.peek() <= duration:
        env.step()

    return {
        "machines": machines,
        "created_parts": created_parts,
        "finished_parts": finished_parts,
        "buffers": {
            "Buffer A": buffer_a,
            "Buffer B": buffer_b,
            "Buffer C": buffer_c
        },
        "duration": duration
    }

# print summary function
def print_line_summary(results):
    machines = results["machines"]
    finished_parts = results["finished_parts"]
    duration = results["duration"]

    total_finished = len(finished_parts)

    throughput = (
        total_finished / duration * 3600
        if duration > 0
        else 0.0
    )

    # lead time includes buffer time and processing time
    average_lead_time = (
        sum(
            part.lead_time
            for part in finished_parts
        ) / total_finished
        if total_finished > 0
        else 0.0
    )

    # identify bottleneck
    bottleneck = max(
        machines,
        key=lambda machine: machine.cycle_time
    )

    theoretical_capacity = (
        3600 / bottleneck.cycle_time
    )

    print("\n========== Line Summary ==========")

    print(f"Simulation duration: {duration} s")
    print(f"Finished products: {total_finished}")

    print(
        f"Observed throughput: "
        f"{throughput:.2f} parts/hr"
    )

    print(
        f"Average lead time: "
        f"{average_lead_time:.2f} s"
    )

    print(f"Bottleneck: {bottleneck.machine_id}")

    print(
        f"Theoretical line capacity: "
        f"{theoretical_capacity:.2f} parts/hr"
    )

    print("\n========== Machine Metrics ==========")

    for machine in machines:
        print(
            f"{machine.machine_id} | "
            f"Operations: {machine.parts_completed} | "
            f"Utilization: "
            f"{machine.utilization(duration):.2f}%"
        )

    print("\n========== Buffer Inventory ==========")

    for name, buffer in results["buffers"].items():
        print(
            f"{name}: {len(buffer.items)} parts"
        )

# print summary
def print_state_summary(results):
    duration = results["duration"]

    print("\n========== Machine State Summary ==========")

    for machine in results["machines"]:
        durations = machine.get_state_durations(
            duration
        )

        print(f"\nMachine: {machine.machine_id}")

        for state, elapsed in durations.items():
            percentage = (
                elapsed / duration * 100
                if duration > 0
                else 0.0
            )

            print(
                f"{state.value.capitalize():<12}"
                f"{elapsed:>7.2f} s "
                f"({percentage:>6.2f}%)"
            )

def main():
    duration = 300

    results = simulate(
        duration,
        buffer_capacity=2
    )

    print_line_summary(results)
    print_state_summary(results)

    output_path = export_operations(
        results["machines"],
        "outputs/line_operations.csv"
    )

    print(f"\nOperations exported to: {output_path}")

    event_path = export_machine_events(
        results["machines"],
        "outputs/machine_events.csv"
    )

    print(f"Machine events exported to: {event_path}")

    interval_path = export_state_intervals(
        results["machines"],
        duration,
        "outputs/state_intervals.csv"
    )

    print(f"State intervals exported to: {interval_path}")

if __name__ == "__main__":
    main()
