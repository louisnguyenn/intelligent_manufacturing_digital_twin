from itertools import count

import simpy

from manufacturing_sim.entities import Part
from manufacturing_sim.machine import Machine

def run_machine(env, machine, duration, part_ids):
    while env.now < duration:
        part = Part(part_id=next(part_ids), created_at=env.now)

        yield env.process(machine.process_part(part))

        part.completed_at = env.now

def simulate(duration):
    if duration < 0:
        raise ValueError("Simulation duration cannot be negative.")

    env = simpy.Environment()

    part_ids = count(1)

    # instantiate multiple machines
    machines = [
        Machine(env, "CNC-01", 25),
        Machine(env, "CNC-02", 35),
        Machine(env, "WASH-01", 20),
        Machine(env, "QC-01", 15)
    ]

    # at time 0, all four machines start processing
    for machine in machines:
        env.process(run_machine(env, machine, duration, part_ids))

    while env.peek() <= duration:
        env.step()

    return machines
