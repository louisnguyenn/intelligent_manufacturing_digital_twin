from itertools import count

import simpy

from manufacturing_sim.entities import Part
from manufacturing_sim.machine import Machine
from manufacturing_sim.export import export_operations

# process machine
def run_machine(env, machine, duration, part_ids):
    while env.now < duration:
        part = Part(part_id=next(part_ids), created_at=env.now)

        yield env.process(machine.process_part(part))

        part.completed_at = env.now

# run simulation
def simulate(duration):
    if duration < 0:
        raise ValueError("Simulation duration cannot be negative.")

    env = simpy.Environment()

    part_ids = count(1)

    # instantiate multiple machines
    machines = [
        Machine(env, "CNC-01", 25),
        Machine(env, "CNC-02", 35),
        Machine(env, "WASH-01", 20),
        Machine(env, "QC-01", 15)
    ]

    # at time 0, all four machines start processing
    for machine in machines:
        env.process(run_machine(env, machine, duration, part_ids))

    while env.peek() <= duration:
        env.step()

    return machines

# print operation summary
def print_machine_summary(machines, duration):
    print("\n========== Production Summary ==========")

    for machine in machines:
        theoretical_throughput = (
            3600 / machine.cycle_time
        )

        observed_throughput = (
            machine.parts_completed / duration * 3600
            if duration > 0
            else 0.0
        )

        print(f"\nMachine: {machine.machine_id}")

        print(
            f"Cycle time: "
            f"{machine.cycle_time} s"
        )

        print(
            f"Parts processed: "
            f"{machine.parts_completed}"
        )

        print(
            f"Theoretical throughput: "
            f"{theoretical_throughput:.2f} parts/hr"
        )

        print(
            f"Observed throughput: "
            f"{observed_throughput:.2f} parts/hr"
        )

        print(
            f"Utilization: "
            f"{machine.utilization(duration):.2f}%"
        )

    total_operations = sum(
        machine.parts_completed
        for machine in machines
    )

    print(
        f"\nTotal completed operations: "
        f"{total_operations}"
    )

def main():
    duration = 120

    machines = simulate(duration)

    print_machine_summary(
        machines,
        duration
    )

    output_path = export_operations(
        machines,
        "outputs/operations.csv"
    )

    print(f"\nOperations exported to: {output_path}")

if __name__ == "__main__":
    main()