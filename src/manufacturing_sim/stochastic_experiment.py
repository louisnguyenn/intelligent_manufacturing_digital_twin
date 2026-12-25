from manufacturing_sim.production_line import (
    simulate,
    print_line_summary
)

def main():
    duration = 28800

    for seed in [42, 43, 44]:
        print(f"\n========== Seed {seed} ==========")

        results = simulate(
            duration=duration,
            buffer_capacity=1,
            cycle_time_cv=0.1,
            seed=seed,
            verbose=False
        )

        print_line_summary(results)


if __name__ == "__main__":
    main()
