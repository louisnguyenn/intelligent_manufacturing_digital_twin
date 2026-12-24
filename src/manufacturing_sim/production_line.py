from itertools import count

import simpy

from manufacturing_sim.entities import Part
from manufacturing_sim.machine import Machine
from manufacturing_sim.export import export_operations

# first/source station
def source_station(
    env,
    machine,
    output_buffer,
    duration,
    part_ids
):
    while env.now < duration:
        part = Part(
            part_id=next(part_ids),
            created_at=env.now
        )

        yield env.process(
            machine.process_part(part)
        )

        yield output_buffer.put(part)

# downstream manufacturing station
def downstream_station(
    env,
    machine,
    input_buffer,
    output_buffer,
    duration,
    finished_parts
):
    while env.now < duration:
        part = yield input_buffer.get()

        # if still within duration, transfer part into next station
        if env.now >= duration:
            yield input_buffer.put(part)
            return

        yield env.process(
            machine.process_part(part)
        )

        if output_buffer is not None:
            yield output_buffer.put(part)

        else:
            part.completed_at = env.now
            finished_parts.append(part)