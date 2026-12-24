from manufacturing_sim.single_machine import simulate
import pytest


def test_parts_completed():
    results = simulate(
        cycle_time=25,
        duration=100
    )

    assert results["parts_completed"] == 4


def test_completion_times():
    results = simulate(
        cycle_time=25,
        duration=100
    )

    expected_times = [25, 50, 75, 100]

    assert results["completion_times"] == expected_times


def test_completion_at_boundary():
    results = simulate(
        cycle_time=25,
        duration=100
    )

    assert results["parts_completed"] == 4


def test_completion_after_boundary():
    results = simulate(
    cycle_time=25,
    duration=99
    )

    assert results["parts_completed"] == 3


@pytest.mark.parametrize(
    "cycle_time, duration, expected_parts",
    [
        (25, 100, 4),
        (30, 100, 3),
        (25, 99, 3),
        (25, 101, 4),
        (25, 24, 0),
        (25, 25, 1),
        (25, 0, 0),
        (25, 28800, 1152),
    ]
)


def test_production_count(
    cycle_time,
    duration,
    expected_parts
):
    results = simulate(cycle_time, duration)

    assert results["parts_completed"] == expected_parts

@pytest.mark.parametrize(
    "cycle_time, duration",
    [
        (0, 100),
        (-25, 100),
        (25, -100),
    ]
)
def test_invalid_parameters(cycle_time, duration):
    with pytest.raises(ValueError):
        simulate(cycle_time, duration)


def test_completed_part_entities():
    results = simulate(
        cycle_time=25,
        duration=100
    )

    parts = results["completed_parts"]

    assert len(parts) == 4

    assert [part.part_id for part in parts] == [
        1, 2, 3, 4
    ]

    assert [part.created_at for part in parts] == [
        0, 25, 50, 75
    ]

    assert [part.completed_at for part in parts] == [
        25, 50, 75, 100
    ]

    assert all(
        part.lead_time == 25
        for part in parts
    )

@pytest.mark.parametrize(
    "cycle_time, duration, expected_utilization",
    [
        (25, 100, 100.0),
        (30, 100, 100.0),
        (25, 24, 100.0),
        (25, 0, 0.0),
    ]
)
def test_machine_utilization(
    cycle_time,
    duration,
    expected_utilization
):
    results = simulate(cycle_time, duration)

    machine = results["machine"]

    assert machine.utilization(duration) == pytest.approx(
        expected_utilization
    )
    