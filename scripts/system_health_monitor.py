import psutil
import logging
from datetime import datetime

CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80
PROCESS_THRESHOLD = 500

logging.basicConfig(
    filename="system_health.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def check_metric(name, value, threshold, unit="%"):
    print(f"{name}: {value}{unit}")

    if value > threshold:
        message = f"ALERT: {name} exceeded threshold ({threshold}{unit})"
        print(message)
        logging.warning(message)
    else:
        logging.info(f"{name}: {value}{unit} - Normal")


def monitor_system():
    print("=" * 50)
    print("       SYSTEM HEALTH MONITOR")
    print("=" * 50)
    print("Timestamp:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("-" * 50)

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    processes = len(psutil.pids())

    check_metric("CPU Usage", cpu, CPU_THRESHOLD)
    check_metric("Memory Usage", memory, MEMORY_THRESHOLD)
    check_metric("Disk Usage", disk, DISK_THRESHOLD)
    check_metric("Running Processes", processes, PROCESS_THRESHOLD, "")

    print("-" * 50)
    print("Health report saved to system_health.log")


if __name__ == "__main__":
    monitor_system()