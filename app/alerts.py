def send_alert(message):
    """Display an alert message."""

    print("=" * 50)
    print(message)
    print("=" * 50)


def send_machine_warning(warnings):
    """Display machine condition warnings."""

    for warning in warnings:
        send_alert(warning)


def send_sensor_alerts(alerts):
    """Display sensor failure alerts."""

    for alert in alerts:
        send_alert(alert)