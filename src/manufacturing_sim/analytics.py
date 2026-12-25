import pandas as pd

def build_state_intervals(machine, duration):
    events = machine.event_history

    intervals = []

    for index, event in enumerate(events):
        start_time = event.timestamp

        if index + 1 < len(events):
            end_time = events[index + 1].timestamp

        else:
            end_time = duration

        if end_time <= start_time:
            continue

        intervals.append({
            "machine_id": machine.machine_id,
            "state": event.new_state,
            "start_time": start_time,
            "end_time": end_time,
            "duration": end_time - start_time
        })

    return intervals

# calculate production KPIs
def calculate_production_kpis(results):
    duration = results["duration"]
    machines = results["machines"]

    finished = results["finished_parts"]
    created = results["created_parts"]

    finished_count = len(finished)
    created_count = len(created)

    throughput = (
        finished_count / duration * 3600
        if duration > 0 else 0.0
    )

    average_lead_time = (
        sum(part.lead_time for part in finished)
        / finished_count
        if finished_count > 0 else 0.0
    )

    wip = created_count - finished_count

    bottleneck = max(
        machines,
        key=lambda machine: machine.cycle_time
    )

    theoretical_capacity = (
        3600 / bottleneck.cycle_time
    )

    return {
        "finished_products": finished_count,
        "created_products": created_count,
        "throughput": throughput,
        "average_lead_time": average_lead_time,
        "wip": wip,
        "bottleneck": bottleneck.machine_id,
        "theoretical_capacity": theoretical_capacity
    }

def calculate_machine_statistics(results):
    duration = results["duration"]

    records = [
        interval
        for machine in results["machines"]
        for interval in build_state_intervals(
            machine, duration
        )
    ]

    df = pd.DataFrame(
        records,
        columns=[
            "machine_id",
            "state",
            "start_time",
            "end_time",
            "duration"
        ]
    )

    statistics = df.pivot_table(
        index="machine_id",
        columns="state",
        values="duration",
        aggfunc="sum",
        fill_value=0
    )

    statistics = statistics.reindex(
        index=[
            machine.machine_id
            for machine in results["machines"]
        ],
        columns=[
            "processing",
            "blocked",
            "starved",
            "idle"
        ],
        fill_value=0
    )

    if duration > 0:
        statistics = statistics / duration * 100

    return statistics
