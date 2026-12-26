from src.database import init_db, add_record, list_records


def test_record_round_trip():
    init_db()
    record_id = add_record("test", {"value": 42}, "Test")
    rows = list_records("test")
    assert record_id > 0
    assert any(row["payload"]["value"] == 42 for row in rows)
