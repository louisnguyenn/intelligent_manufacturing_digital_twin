import csv
from pathlib import Path

from manufacturing_sim.analytics import (
    build_state_intervals
)

def export_operations(machines, output_path):
    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    records = []

    for machine in machines:
        for record in machine.operation_history:
            records.append(record)

    records.sort(
        key=lambda record: record.start_time
    )

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "machine_id",
            "part_id",
            "start_time",
            "end_time",
            "duration"
        ])

        for record in records:
            writer.writerow([
                record.machine_id,
                record.part_id,
                record.start_time,
                record.end_time,
                record.duration
            ])

    return output_path

# export all machine events
def export_machine_events(machines, output_path):
    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    events = [
        event
        for machine in machines
        for event in machine.event_history
    ]

    # timestamp ordered event stream
    events.sort(key=lambda event: event.timestamp)

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "machine_id",
            "timestamp",
            "previous_state",
            "new_state"
        ])

        for event in events:
            writer.writerow([
                event.machine_id,
                event.timestamp,
                event.previous_state,
                event.new_state
            ])

    return output_path

def export_state_intervals(
    machines,
    duration,
    output_path
):
    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    intervals = [
        interval
        for machine in machines
        for interval in build_state_intervals(
            machine, duration
        )
    ]

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "machine_id",
                "state",
                "start_time",
                "end_time",
                "duration"
            ]
        )

        writer.writeheader()
        writer.writerows(intervals)

    return output_path
