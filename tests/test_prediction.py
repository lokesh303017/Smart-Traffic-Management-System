from src.traffic_predictor import forecast_last_value


def test_forecast_length_and_nonnegative():
    forecast = forecast_last_value([10, 11, 12], 4)
    assert len(forecast) == 4
    assert all(value >= 0 for value in forecast)
