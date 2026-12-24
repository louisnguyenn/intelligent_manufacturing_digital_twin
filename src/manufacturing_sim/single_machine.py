import simpy
from manufacturing_sim.entities import Part


def run_machine(env, cycle_time, duration, stats):
    while env.now < duration:
        part = Part(
            part_id=stats["parts_completed"] + 1,
            created_at=env.now
        )

        print(f"[{env.now:>3} s] Started part {part.part_id}")

        yield env.timeout(cycle_time)

        part.completed_at = env.now

        stats["parts_completed"] += 1
        stats["completion_times"].append(env.now)
        stats["completed_parts"].append(part)

        print(f"[{env.now:>3} s] Completed part {part.part_id}")


def simulate(cycle_time, duration):
    if cycle_time <= 0:
        raise ValueError(
        "Cycle time must be greater than zero."
        )

    if duration < 0:
        raise ValueError(
            "Simulation duration cannot be negative."
        )

    env = simpy.Environment()
    
    stats = {
        "parts_completed": 0,
        "completion_times": [],
        "completed_parts": []
    }

    env.process(run_machine(env, cycle_time, duration, stats))

    while env.peek() <= duration:
        env.step()

    return stats


def main():
    cycle_time = 25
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

if __name__ == "__main__":
    main()
