import csv
import os
from datetime import datetime


FILE_NAME = "sensor_data.csv"


def save_reading(reading, machine_warnings, sensor_alerts):
    """Save sensor readings and status to a CSV file."""

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "vibration",
                "temperature",
                "pressure",
                "machine_status",
                "sensor_status"
            ])

        machine_status = (
            "ABNORMAL" if machine_warnings else "NORMAL"
        )

        sensor_status = (
            "FAILURE" if sensor_alerts else "NORMAL"
        )

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            reading.get("vibration"),
            reading.get("temperature"),
            reading.get("pressure"),
            machine_status,
            sensor_status
        ])