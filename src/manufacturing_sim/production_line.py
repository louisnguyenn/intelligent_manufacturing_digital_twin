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

# simulate line
def simulate(duration):
    if duration < 0:
        raise ValueError(
            "Simulation duration cannot be negative."
        )

    env = simpy.Environment()

    part_ids = count(1)
    finished_parts = [] # contains entities that completed all four manufacturing operations

    # instantiate machines
    cnc_1 = Machine(env, "CNC-01", 25)
    cnc_2 = Machine(env, "CNC-02", 35)
    washer = Machine(env, "WASH-01", 20)
    inspection = Machine(env, "QC-01", 15)

    machines = [
        cnc_1,
        cnc_2,
        washer,
        inspection
    ]

    # create buffers (FIFO material buffers)
    buffer_a = simpy.Store(env)
    buffer_b = simpy.Store(env)
    buffer_c = simpy.Store(env)

    # register first machine
    env.process(
        source_station(
            env,
            cnc_1,
            buffer_a,
            duration,
            part_ids
        )
    )

    # secondary machining
    env.process(
        downstream_station(
            env,
            cnc_2,
            buffer_a,
            buffer_b,
            duration,
            finished_parts
        )
    )

    # washing
    env.process(
        downstream_station(
            env,
            washer,
            buffer_b,
            buffer_c,
            duration,
            finished_parts
        )
    )

    # quality inspection
    env.process(
        downstream_station(
            env,
            inspection,
            buffer_c,
            None,
            duration,
            finished_parts
        )
    )

    while env.peek() <= duration:
        env.step()

    return {
        "machines": machines,
        "finished_parts": finished_parts,
        "buffers": {
            "Buffer A": buffer_a,
            "Buffer B": buffer_b,
            "Buffer C": buffer_c
        },
        "duration": duration
    }
