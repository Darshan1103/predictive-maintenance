import time


# Demonstration thresholds
VIBRATION_MAX = 5.0
TEMPERATURE_MAX = 75.0
PRESSURE_MAX = 7.0
PRESSURE_MIN = 2.0

# Sensor should provide a reading within this time
SENSOR_TIMEOUT = 15


def check_machine_condition(reading):
    """Check whether machine operating conditions are abnormal."""

    warnings = []

    vibration = reading.get("vibration")
    temperature = reading.get("temperature")
    pressure = reading.get("pressure")

    if vibration is not None and vibration > VIBRATION_MAX:
        warnings.append("WARNING: High vibration detected")

    if temperature is not None and temperature > TEMPERATURE_MAX:
        warnings.append("WARNING: High temperature detected")

    if pressure is not None and pressure > PRESSURE_MAX:
        warnings.append("WARNING: High pressure detected")

    if pressure is not None and pressure < PRESSURE_MIN:
        warnings.append("WARNING: Low pressure detected")

    return warnings


def check_sensor_health(reading, last_update_times):
    """Check whether any sensor has failed or stopped sending data."""

    alerts = []
    current_time = time.time()

    sensors = ["vibration", "temperature", "pressure"]

    for sensor in sensors:

        value = reading.get(sensor)

        # Check for missing or invalid reading
        if value is None:
            alerts.append(
                f"ALERT: {sensor.capitalize()} sensor has stopped sending readings"
            )
            continue

        # Check for sensor timeout
        last_update = last_update_times.get(sensor)

        if last_update is not None:
            if current_time - last_update > SENSOR_TIMEOUT:
                alerts.append(
                    f"ALERT: {sensor.capitalize()} sensor communication timeout"
                )

    return alerts