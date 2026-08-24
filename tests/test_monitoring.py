from app.monitoring import check_machine_condition, check_sensor_health


def test_normal_machine_condition():
    reading = {
        "vibration": 2.5,
        "temperature": 55.0,
        "pressure": 4.5
    }

    warnings = check_machine_condition(reading)

    assert warnings == []


def test_high_vibration():
    reading = {
        "vibration": 7.5,
        "temperature": 58.0,
        "pressure": 4.8
    }

    warnings = check_machine_condition(reading)

    assert "WARNING: High vibration detected" in warnings


def test_high_temperature():
    reading = {
        "vibration": 2.5,
        "temperature": 82.0,
        "pressure": 4.8
    }

    warnings = check_machine_condition(reading)

    assert "WARNING: High temperature detected" in warnings


def test_high_pressure():
    reading = {
        "vibration": 2.5,
        "temperature": 58.0,
        "pressure": 8.2
    }

    warnings = check_machine_condition(reading)

    assert "WARNING: High pressure detected" in warnings


def test_low_pressure():
    reading = {
        "vibration": 2.5,
        "temperature": 58.0,
        "pressure": 1.2
    }

    warnings = check_machine_condition(reading)

    assert "WARNING: Low pressure detected" in warnings


def test_temperature_sensor_failure():
    reading = {
        "vibration": 2.5,
        "temperature": None,
        "pressure": 4.8
    }

    last_update_times = {}

    alerts = check_sensor_health(
        reading,
        last_update_times
    )

    assert "ALERT: Temperature sensor has stopped sending readings" in alerts