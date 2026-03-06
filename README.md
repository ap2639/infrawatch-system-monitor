# InfraWatch System Monitor

Python-based infrastructure monitoring tool that tracks system health metrics including CPU usage, memory usage, disk utilization, and network traffic.

## Overview

InfraWatch is a lightweight system monitoring tool designed to simulate the type of internal utility used by infrastructure and IT operations teams. It collects core system metrics, detects threshold-based alerts, logs historical data, and generates visual reports.

## Features

- Monitors CPU, memory, disk, and network usage
- Generates automated threshold-based alerts
- Logs system health data into CSV format
- Produces historical CPU and memory trend charts
- Writes monitoring events to a log file

## Tech Stack

- Python
- psutil
- pandas
- matplotlib

## Project Structure

```text
infrawatch-system-monitor/
│
├── output/
│   ├── system_report.csv
│   ├── cpu_usage_chart.png
│   ├── memory_usage_chart.png
│   └── system_monitor.log
│
├── src/
│   └── monitor.py
│
├── main.py
├── requirements.txt
└── README.md
