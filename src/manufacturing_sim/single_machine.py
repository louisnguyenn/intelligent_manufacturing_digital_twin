import simpy
from manufacturing_sim.entities import Part
from manufacturing_sim.machine import Machine


def run_machine(env, machine, duration):
    while env.now < duration:
        part = Part(
            part_id=machine.parts_completed + 1,
            created_at=env.now
        )

        yield env.process(
            machine.process_part(part)
        )

        part.completed_at = env.now


def simulate(cycle_time, duration):
    if duration < 0:
        raise ValueError("Simulation duration cannot be negative.")

    env = simpy.Environment()

    # instantiate machine
    machine = Machine(env=env, machine_id="CNC-01", cycle_time=cycle_time)

    env.process(run_machine(env, machine, duration))

    while env.peek() <= duration:
        env.step()

    return {
        "parts_completed": machine.parts_completed,
        "completion_times": machine.completion_times,
        "completed_parts": machine.completed_parts,
        "machine": machine
    }


def main():
    cycle_time = 30
    duration = 100

    results = simulate(cycle_time, duration)

    print("\n========== Part History ==========")

    for part in results["completed_parts"]:
        print(
            f"Part {part.part_id} | "
            f"Created: {part.created_at} s | "
            f"Completed: {part.completed_at} s | "
            f"Lead time: {part.lead_time} s"
        )

    theoretical_throughput = 3600 / cycle_time

    observed_throughput = (
        results["parts_completed"] / duration
    ) * 3600

    machine = results["machine"]

    print("\n========== Machine Metrics ==========")

    print(f"Machine ID: {machine.machine_id}")
    print(f"State: {machine.state.value}")
    print(f"Parts processed: {machine.parts_completed}")

    print(
        f"Completed processing time: "
        f"{machine.total_processing_time:.2f} s"
    )

    print(
        f"Utilization: "
        f"{machine.utilization(duration):.2f}%"
    )

if __name__ == "__main__":
    main()
