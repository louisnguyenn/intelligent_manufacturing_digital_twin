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
