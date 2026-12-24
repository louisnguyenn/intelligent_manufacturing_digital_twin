Discrete-event simulation (DES)
- represents a system as a sequence of events occurring at specific points in time
- e.g., machine completing a part, operator loading a machine

Components of a discrete-event simulation

|Concept|Definition|Manufacturing example|
|---|---|---|
|Simulation clock|Current simulated time|2,400 seconds into a shift|
|Event|An occurrence that changes system state|Part completed|
|Process|A sequence of activities and events|Machining a component|
|Entity|An object moving through the system|Raw material or manufactured part|
|Resource|A limited-capacity asset|CNC machine or operator|
|Queue|Entities waiting for an activity or resource|Parts waiting for machining|
Calculating production throughput
- Theoretical throughput: TH = 3600 / cycle time
- Observed throughput: TH = parts completed / duration

Verification vs. validation
- Verification: did we build the model correctly?
- Validation: did we build the correct model?

Software testing:
- Arrange-Act-Assert (AAA) pattern
- Arrange: prepare the inputs
- Act: execute the implementation
- Assert: verify the result
