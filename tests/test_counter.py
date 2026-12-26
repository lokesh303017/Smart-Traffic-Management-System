from src.vehicle_counter import count_unique_tracks


def test_unique_track_count():
    assert count_unique_tracks({1: [(1, 1)], 2: [(2, 2)]}) == {"unique_vehicles": 2}
