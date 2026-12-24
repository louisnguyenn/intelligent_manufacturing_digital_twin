import simpy


def run_machine(env, cycle_time, duration):
    parts_completed = 0

    while env.now < duration:
        print(f"[{env.now:>3} s] Started part {parts_completed + 1}")

        yield env.timeout(cycle_time)

        parts_completed += 1

        print(f"[{env.now:>3} s] Completed part {parts_completed}")


def main():
    cycle_time = 30
    duration = 100

    env = simpy.Environment()

    env.process(run_machine(env, cycle_time, duration))

    while env.peek() <= duration:
        env.step()


if __name__ == "__main__":
    main()
