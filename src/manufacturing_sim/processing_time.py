import random

class ProcessingTimeModel:
    def __init__(
            self,
            mean: float,
            coefficient_of_variation: float = 0.0,
            seed: int | None = None
    ):
        if mean <= 0:
            raise ValueError("Mean must be positive.")

        if coefficient_of_variation < 0:
            raise ValueError("Coefficient of variation cannot be negative.")

        self.mean = mean
        self.coefficient_of_variation = (coefficient_of_variation)

        self.rng = random.Random(seed)

    @property
    def standard_deviation(self) -> float:
        return (
            self.mean
            * self.coefficient_of_variation
        )

    # sample a processing time
    def sample(self) -> float:
        # if variability is 0, the model is deterministic
        if self.standard_deviation == 0:
            return self.mean

        while True:
            duration = self.rng.gauss(
                self.mean,
                self.standard_deviation
            )

            if duration > 0:
                return duration
