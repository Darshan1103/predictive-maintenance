import random


def generate_normal_reading():
    """Generate normal sensor values."""

    vibration = round(random.uniform(1.0, 4.0), 2)
    temperature = round(random.uniform(40.0, 70.0), 2)
    pressure = round(random.uniform(3.0, 6.0), 2)

    return {
        "vibration": vibration,
        "temperature": temperature,
        "pressure": pressure
    }


def generate_test_reading(mode):
    """Generate readings for different test cases."""

    if mode == "normal":
        return generate_normal_reading()

    elif mode == "high_vibration":
        return {
            "vibration": 7.5,
            "temperature": 58.0,
            "pressure": 4.8
        }

    elif mode == "high_temperature":
        return {
            "vibration": 2.5,
            "temperature": 82.0,
            "pressure": 4.8
        }

    elif mode == "high_pressure":
        return {
            "vibration": 2.5,
            "temperature": 58.0,
            "pressure": 8.2
        }

    elif mode == "low_pressure":
        return {
            "vibration": 2.5,
            "temperature": 58.0,
            "pressure": 1.2
        }

    elif mode == "vibration_failure":
        return {
            "vibration": None,
            "temperature": 58.0,
            "pressure": 4.8
        }

    elif mode == "temperature_failure":
        return {
            "vibration": 2.5,
            "temperature": None,
            "pressure": 4.8
        }

    elif mode == "pressure_failure":
        return {
            "vibration": 2.5,
            "temperature": 58.0,
            "pressure": None
        }

    else:
        raise ValueError("Invalid test mode")