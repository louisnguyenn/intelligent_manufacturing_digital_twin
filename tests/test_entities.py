from manufacturing_sim.entities import Part


def test_part_initialization():
    part = Part(
        part_id=1,
        created_at=0
    )

    assert part.part_id == 1
    assert part.created_at == 0
    assert part.completed_at is None


def test_incomplete_part_lead_time():
    part = Part(
        part_id=1,
        created_at=0
    )

    assert part.lead_time is None


def test_completed_part_lead_time():
    part = Part(
        part_id=1,
        created_at=25,
        completed_at=50
    )

    assert part.lead_time == 25
    