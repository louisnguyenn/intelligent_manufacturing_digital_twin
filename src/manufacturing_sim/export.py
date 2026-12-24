import csv
from pathlib import Path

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
