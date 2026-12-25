Machine utilization:

U = (time_processing / time_observation) * 100%

- utilization measures how much time the machine spends working, not how much finished output it produces

Concurrent manufacturing machines:
- concurrency: multiple processes/machines operating simultaneously

Concurrency vs Parallelism:
- multiple tasks make progress during overlapping periods vs multiple tasks physically execute simultaneously

Pipelined production:
- different stages of production work on different parts simultaneously
- improves throughput without reducing the time required to manufacture an individual part
- as production volume increases, benefit of pipelining become increasingly significant
- disadvantage: inventory accumulation, when a machine produces faster than the next machine can consume
- individual parts can spend long periods waiting for processing

The bottleneck:
- a machine whose cycle time is much slower than others
- improving a non-bottleneck machine does not necessarily increase overall production throughput

Manufacturing lead time:
- lead time: time waiting in buffers + processing time

Buffer:
- time spend waiting for the part to be processed in the next operation
- in a real factory, buffers cannot grow indefinitely -> inventory accumulation
- eventually, buffer becomes full and the machine must stop producing, decreasing utilization, called blocking

Manufacturing traceability:
- enables engineers to trace parts and investigate quality defects, process deviations, reconstruct production histories, and correlate equipment conditions with product quality

Work in progress (WIP):

WIP = parts_entered - parts_finished

Finite buffers:
- finite number of inventory that a buffer can store, if buffer is full then it creates blocking
- e.g. flow rack between two CNC machines, only has enough space for 5 trays
- once trays are filled, the upstream machine cannot continue transferring material

Two manufacturing conditions that arise from material flow:
1. Blocking
	- downstream constraint
	- first machine cannot release its part because downstream buffer is full
2. Starvation
	- upstream constraint
	- next machine is ready but cannot begin processing because no material has arrived
- both conditions are non-processing states (machines are not running)

|State|Meaning|Potential engineering solution|
|---|---|---|
|Processing|Performing an operation|Reduce cycle time|
|Blocked|Unable to release material|Improve downstream capacity|
|Starved|Waiting for incoming material|Improve upstream supply|
|Idle|Not assigned work or waiting outside active production|Improve scheduling|
|Down (future)|Equipment failure|Maintenance|
|Maintenance (future)|Equipment being serviced|Maintenance optimization|

- lower machine utilization can be acceptable if system throughput is maintained while inventory is reduced

Every time a machine state changes, we can:
- calculate how long it remained in its previous state
- add that duration to its accumulated state history
- update its current state
- record the timestamp of the transition

Event-driven data:

|Data type|Example|Application|
|---|---|---|
|Aggregate metrics|CNC-01 utilization = 91.67%|KPI dashboards|
|Event data|CNC-01 became blocked at 225 s|Diagnostics, digital twin|
|Time-series data|Motor temperature sampled every second|Predictive maintenance, ML|
Gantt chart:
- a collection of horizontal bars positioned along a time axis
- used to visualize state transitions. state durations, and operations
