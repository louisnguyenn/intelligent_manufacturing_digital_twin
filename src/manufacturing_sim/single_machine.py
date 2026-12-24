import simpy


def run_machine(env, cycle_time, duration, stats):
    parts_completed = 0

    while env.now < duration:
        print(f"[{env.now:>3} s] Started part {parts_completed + 1}")

        yield env.timeout(cycle_time)

        stats["parts_completed"] += 1
        stats["completion_times"].append(env.now)

        print(f"[{env.now:>3} s] Completed part {parts_completed}")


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
        "completion_times": []
    }

    env.process(run_machine(env, cycle_time, duration, stats))

    while env.peek() <= duration:
        env.step()

    return stats


def main():
    cycle_time = 25
    duration = 100

    results = simulate(cycle_time, duration)

    theoretical_throughput = 3600 / cycle_time

    observed_throughput = (
        results["parts_completed"] / duration
    ) * 3600

if __name__ == "__main__":
    main()
