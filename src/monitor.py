import os
import psutil
import pandas as pd
import datetime
import logging
import matplotlib.pyplot as plt

CPU_THRESHOLD = 85
MEMORY_THRESHOLD = 85
DISK_THRESHOLD = 90

OUTPUT_DIR = "output"
CSV_FILE = os.path.join(OUTPUT_DIR, "system_report.csv")
CPU_CHART = os.path.join(OUTPUT_DIR, "cpu_usage_chart.png")
MEMORY_CHART = os.path.join(OUTPUT_DIR, "memory_usage_chart.png")
LOG_FILE = os.path.join(OUTPUT_DIR, "system_monitor.log")

os.makedirs(OUTPUT_DIR, exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def get_system_metrics():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    network = psutil.net_io_counters()

    return {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu_usage": cpu,
        "memory_usage": memory,
        "disk_usage": disk,
        "bytes_sent": network.bytes_sent,
        "bytes_received": network.bytes_recv,
    }


def check_alerts(metrics):
    alerts = []

    if metrics["cpu_usage"] > CPU_THRESHOLD:
        alerts.append(f"High CPU usage: {metrics['cpu_usage']}%")

    if metrics["memory_usage"] > MEMORY_THRESHOLD:
        alerts.append(f"High memory usage: {metrics['memory_usage']}%")

    if metrics["disk_usage"] > DISK_THRESHOLD:
        alerts.append(f"Disk almost full: {metrics['disk_usage']}%")

    return alerts


def get_system_status(alerts):
    return "WARNING" if alerts else "HEALTHY"


def save_metrics(metrics):
    df = pd.DataFrame([metrics])

    file_exists = os.path.isfile(CSV_FILE)
    df.to_csv(CSV_FILE, mode="a", header=not file_exists, index=False)


def generate_charts():
    if not os.path.isfile(CSV_FILE):
        return

    df = pd.read_csv(CSV_FILE)

    if df.empty:
        return

    plt.figure(figsize=(10, 5))
    plt.plot(df["timestamp"], df["cpu_usage"])
    plt.title("CPU Usage Over Time")
    plt.xlabel("Timestamp")
    plt.ylabel("CPU Usage (%)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(CPU_CHART)
    plt.close()

    plt.figure(figsize=(10, 5))
    plt.plot(df["timestamp"], df["memory_usage"])
    plt.title("Memory Usage Over Time")
    plt.xlabel("Timestamp")
    plt.ylabel("Memory Usage (%)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(MEMORY_CHART)
    plt.close()


def print_report(metrics, alerts):
    status = get_system_status(alerts)

    print("\n" + "=" * 35)
    print("        INFRAWATCH REPORT")
    print("=" * 35)
    print(f"Timestamp      : {metrics['timestamp']}")
    print(f"CPU Usage      : {metrics['cpu_usage']}%")
    print(f"Memory Usage   : {metrics['memory_usage']}%")
    print(f"Disk Usage     : {metrics['disk_usage']}%")
    print(f"Bytes Sent     : {metrics['bytes_sent']}")
    print(f"Bytes Received : {metrics['bytes_received']}")
    print(f"System Status  : {status}")

    if alerts:
        print("\nAlerts:")
        for alert in alerts:
            print(f"- {alert}")
    else:
        print("\nAlerts: None")

    print("=" * 35 + "\n")


def main():
    metrics = get_system_metrics()
    alerts = check_alerts(metrics)

    save_metrics(metrics)
    generate_charts()
    print_report(metrics, alerts)

    if alerts:
        for alert in alerts:
            logging.warning(alert)
    else:
        logging.info("System healthy")


if __name__ == "__main__":
    main()