from pathlib import Path

import pandas as pd

from manufacturing_sim.production_line import simulate

from manufacturing_sim.analytics import (
    calculate_production_kpis,
    calculate_machine_statistics
)

# simulate an experiement, args = capacity, duration
def run_buffer_experiment(capacity, duration):
    results = simulate(
        duration=duration,
        buffer_capacity=capacity,
        verbose=False
    )

    kpis = calculate_production_kpis(results)
    statistics = calculate_machine_statistics(results)

    return {
        "buffer_capacity": capacity,
        "duration": duration,
        "finished_products": kpis["finished_products"],
        "throughput": kpis["throughput"],
        "average_lead_time": kpis["average_lead_time"],
        "final_wip": kpis["wip"],

        "cnc_01_utilization":
            statistics.loc["CNC-01", "processing"],

        "cnc_01_blocked":
            statistics.loc["CNC-01", "blocked"],

        "cnc_02_utilization":
            statistics.loc["CNC-02", "processing"],

        "cnc_02_starved":
            statistics.loc["CNC-02", "starved"]
    }

# evaluate a collection of input configurations in a dataframe
def run_buffer_sweep(capacities, duration):
    records = []

    for capacity in capacities:
        print(
            f"Running experiment: "
            f"buffer capacity = {capacity}"
        )

        record = run_buffer_experiment(
            capacity, duration
        )

        records.append(record)

    return pd.DataFrame(records)

def main():
    duration = 8 * 60 * 60

    capacities = [
        1, 2, 3, 5, 10, 20, 50, 100
    ]

    df = run_buffer_sweep(
        capacities,
        duration
    )

    output_dir = Path("outputs")
    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = (
        output_dir / "buffer_experiments.csv"
    )

    df.to_csv(output_path, index=False)

    print("\n========== Experiment Results ==========")

    print(
        df.round(2).to_string(index=False)
    )

    print(f"\nResults exported to: {output_path}")


if __name__ == "__main__":
    main()
