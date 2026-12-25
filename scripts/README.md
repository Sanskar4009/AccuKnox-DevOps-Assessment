# Problem Statement 2 – DevOps Automation Scripts

## Overview

This section implements two Python-based DevOps automation scripts as part of the AccuKnox DevOps Trainee Practical Assessment.

### Selected Objectives

1. System Health Monitoring Script
2. Application Health Checker

## 1. System Health Monitoring Script

The script monitors system resources and generates alerts whenever predefined thresholds are exceeded.

### Features

- CPU utilization monitoring
- Memory utilization monitoring
- Disk space monitoring
- Running process count
- Configurable thresholds
- Console alerts
- Timestamp-based logging
- Windows and Linux compatibility

### Threshold Configuration

| Metric | Threshold |
|---|---|
| CPU Usage | 80% |
| Memory Usage | 80% |
| Disk Usage | 80% |
| Running Processes | 500 |

### Installation

```bash
pip install -r requirements.txt
```

### Execution

```bash
python system_health_monitor.py
```

The script generates a report in the console and stores monitoring information in `system_health.log`.

### Linux Testing Using Docker

Run the following command from the scripts directory using Windows CMD:

```cmd
docker run --rm -v "%cd%:/app" -w /app python:3.12-slim sh -c "pip install -r requirements.txt && python system_health_monitor.py"
```

### Actual Testing Results

| Metric | Windows | Linux Container |
|---|---|---|
| CPU Usage | 36.5% | 25.6% |
| Memory Usage | 96.8% | 32.2% |
| Disk Usage | 71.9% | 1.1% |
| Running Processes | 387 | 2 |
| Execution | Passed | Passed |

A memory usage alert was successfully generated when Windows memory utilization exceeded the configured threshold of 80%.

The Linux container test demonstrates Linux compatibility. Container metrics may differ from physical host metrics.

### Screenshots

#### Windows Testing

![Windows Monitoring](../screenshots/system-health-windows.png)

#### Linux Testing

![Linux Monitoring](../screenshots/system-health-linux.png)

## 2. Application Health Checker

The application health checker determines application availability by examining HTTP response status codes and connection errors.

### Features

- HTTP and HTTPS support
- HTTP status code validation
- Application UP/DOWN detection
- Response time measurement
- Custom TLS certificate verification
- Five-second request timeout
- Connection error handling
- Automation-friendly exit codes
- No external Python dependencies

### Health Classification

| Condition | Status |
|---|---|
| HTTP 2xx | UP |
| HTTP 4xx or 5xx | DOWN |
| Connection refused | DOWN |
| Request timeout | DOWN |
| TLS verification failure | DOWN |

### Usage

```bash
python application_health_checker.py URL
```

### HTTPS Testing with Wisecow

The following command uses the locally generated TLS certificate:

```cmd
python application_health_checker.py https://wisecow.local --cert ..\tls.crt
```

### Unavailable Application Testing

```bash
python application_health_checker.py http://127.0.0.1:59999
```

### HTTP Error Testing

```bash
python application_health_checker.py https://httpbin.org/status/503
```

### Actual Testing Results

| Test | HTTP Status | Application Status | Result |
|---|---|---|---|
| Wisecow HTTPS | 200 | UP | Passed |
| Unavailable local port | N/A | DOWN | Passed |
| Server unavailable | 503 | DOWN | Passed |

The Wisecow HTTPS application returned HTTP 200 with a measured response time of 1391.87 milliseconds.

### Exit Codes

- 0: Application is UP.
- 1: Application is DOWN.

### Screenshot

![Application Health Checker](../screenshots/application-health-checker.png)

## Technology Stack

- Python 3.12
- psutil 7.2.2
- Python Logging
- urllib
- SSL
- Docker
- Linux

## Limitations and Future Improvements

- System monitoring currently runs once per execution and can be scheduled using cron.
- Application availability is determined using HTTP responses rather than functional business logic.
- Continuous monitoring and historical uptime reporting can be added.
- Email and webhook-based alerts can be integrated.

## Conclusion

Both selected objectives have been successfully implemented and tested. The scripts demonstrate system resource monitoring, threshold-based alerting, application availability checking, HTTPS verification, and error handling.

Developed as part of the AccuKnox DevOps Trainee Practical Assessment.