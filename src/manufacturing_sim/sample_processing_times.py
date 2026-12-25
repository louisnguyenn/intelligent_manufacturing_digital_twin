from statistics import mean, stdev

from manufacturing_sim.processing_time import (
    ProcessingTimeModel
)

def main():
    model = ProcessingTimeModel(
        mean=35,
        coefficient_of_variation=0.1,
        seed=42
    )

    samples = [
        model.sample()
        for _ in range(1000)
    ]

    print("First 10 samples:")

    for sample in samples[:10]:
        print(f"{sample:.2f} s")

    print("\n========== Sample Statistics ==========")

    print(f"Samples: {len(samples)}")
    print(f"Expected mean: {model.mean:.2f} s")
    print(f"Observed mean: {mean(samples):.2f} s")

    print(
        f"Expected standard deviation: "
        f"{model.standard_deviation:.2f} s"
    )

    print(
        f"Observed standard deviation: "
        f"{stdev(samples):.2f} s"
    )

    print(f"Minimum: {min(samples):.2f} s")
    print(f"Maximum: {max(samples):.2f} s")


if __name__ == "__main__":
    main()
