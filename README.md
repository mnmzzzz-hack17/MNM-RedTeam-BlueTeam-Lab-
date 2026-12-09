# MNM-RedTeam-BlueTeam-Lab
 Overview

The MNM Red Team & Blue Team Cybersecurity Playground
is an educational cybersecurity project designed to
demonstrate fundamental security monitoring, threat
detection, log analysis, and incident response concepts.

The project uses Python and synthetic security event
data to simulate a basic security operations workflow.

## Project Objectives

- Analyze authentication event logs.
- Identify repeated failed login attempts.
- Generate alerts based on configurable thresholds.
- Document suspicious activity.
- Develop defensive security recommendations.
- Demonstrate foundational SOC analyst skills.

## Technologies Used

| Technology | Purpose |

| Python | Detection automation |
| CSV | Security event storage |
| GitHub | Version control and documentation |
| Markdown | Technical reporting |

## Repository Structure

```text
MNM-Red-Team-Blue-Team-Lab/
├── README.md
├── detector.py
├── sample_logs.csv
├── incident_report.md
├── requirements.txt
└── .gitignore
```

## How It Works

1. Synthetic authentication records are stored in CSV format.
2. The Python detection program reads the records.
3. Failed login attempts are grouped by source IP.
4. The program compares activity against a detection threshold.
5. Suspicious patterns generate security alerts.
6. Findings are documented in an incident report.

## Installation and Execution

Requirements:
- Python 3.10 or newer
- Git

Clone the repository:

```bash
git clone https://github.com/mnmzzzz-hack17/MNM-Red-Team-Blue-Team-Lab.git
```

Navigate into the project:

```bash
cd MNM-Red-Team-Blue-Team-Lab
```

Run the detection program:

```bash
python detector.py
```

On some Windows installations, use:

```bash
py detector.py
```

## Example Detection

The program identifies a simulated source IP that
generates five or more failed login attempts.

Expected alert:

```text
[HIGH] Suspicious login activity detected
Source IP: 192.168.1.15
Failed attempts: 5
Detection threshold: 5
```

## Security Concepts Demonstrated

- Authentication monitoring
- Security event analysis
- Suspicious activity detection
- Basic threat identification
- Incident response documentation
- Defensive security recommendations
- Python automation

## Project Limitations

This is an introductory detection prototype.

It uses synthetic data and a basic threshold-based
detection approach. It does not provide real-time
network monitoring, time-window analysis, user
attribution, or production SIEM functionality.

## Future Improvements

- Add timestamp-based detection windows.
- Create automated security reports.
- Add graphical event analysis.
- Integrate additional synthetic security events.
- Develop a dashboard for security alerts.
- Expand detection logic and testing.

## Ethical Considerations

This project operates using fictional security data
in a controlled educational environment.

It is intended for cybersecurity education,
defensive security research, and portfolio development.

## Author

MNM

Computer Science | Cybersecurity

GitHub Portfolio Project
