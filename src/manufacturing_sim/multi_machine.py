from itertools import count

import simpy

from manufacturing_sim.entities import Part
from manufacturing_sim.machine import Machine

def run_machine(env, machine, duration, part_ids):
    while env.now < duration:
        part = Part(part_id=next(part_ids), created_at=env.now)

        yield env.process(machine.process_part(part))

        part.completed_at = env.now

