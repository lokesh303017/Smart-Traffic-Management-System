from src.tracker import CentroidTracker


def test_centroid_tracker_persists_id():
    tracker = CentroidTracker(max_distance=100)
    first = tracker.update([(0, 0, 10, 10)])
    second = tracker.update([(1, 1, 11, 11)])
    assert first == [1]
    assert second == [1]
