from storage import save_reading

import argparse
import time
import os

from sensor_simulator import generate_test_reading
from monitoring import check_machine_condition, check_sensor_health
from alerts import send_machine_warning, send_sensor_alerts


def main():
    parser = argparse.ArgumentParser(
        description="Industrial IoT Predictive Maintenance Monitor"
    )

    parser.add_argument(
        "--mode",
        default=os.getenv("TEST_MODE", "normal"),
        choices=[
            "normal",
            "high_vibration",
            "high_temperature",
            "high_pressure",
            "low_pressure",
            "vibration_failure",
            "temperature_failure",
            "pressure_failure"
        ],
        help="Select the sensor test mode"
    )

    args = parser.parse_args()

    print("Industrial IoT Predictive Maintenance Monitor")
    print(f"Test mode: {args.mode}")
    print("Press Ctrl+C to stop")
    print()

    last_update_times = {
        "vibration": time.time(),
        "temperature": time.time(),
        "pressure": time.time()
    }

    try:
        while True:

            reading = generate_test_reading(args.mode)

            print("-" * 50)
            print(f"Vibration: {reading['vibration']} mm/s")
            print(f"Temperature: {reading['temperature']} °C")
            print(f"Pressure: {reading['pressure']} bar")

            current_time = time.time()

            # Update time only when a valid reading is received
            if reading["vibration"] is not None:
                last_update_times["vibration"] = current_time

            if reading["temperature"] is not None:
                last_update_times["temperature"] = current_time

            if reading["pressure"] is not None:
                last_update_times["pressure"] = current_time

            # Check machine condition
            warnings = check_machine_condition(reading)

            if warnings:
                send_machine_warning(warnings)
            else:
                print("Machine Status: NORMAL")

            # Check sensor health
            sensor_alerts = check_sensor_health(
                reading,
                last_update_times
            )

            if sensor_alerts:
                send_sensor_alerts(sensor_alerts)

            save_reading(
                reading,
                warnings,
                sensor_alerts
            )

            time.sleep(5)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


if __name__ == "__main__":
    main()