import csv
from collections import defaultdict
from pathlib import Path

LOG_FILE = Path(__file__).parent / "sample_logs.csv"
FAILED_LOGIN_THRESHOLD = 5


def analyze_logs():
    failed_attempts = defaultdict(list)
    total_events = 0
    successful_logins = 0

    print("\n" + "=" * 55)
    print("       MNM CYBERSECURITY DETECTION SYSTEM")
    print("=" * 55)

    try:
        with LOG_FILE.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required_fields = {
                "timestamp", "source_ip", "username",
                "event_type", "status"
            }

            if not required_fields.issubset(reader.fieldnames or []):
                print("[ERROR] CSV file is missing required columns.")
                return

            for row in reader:
                total_events += 1

                if row["event_type"] == "login":
                    if row["status"] == "failed":
                        failed_attempts[row["source_ip"]].append(
                            row["timestamp"]
                        )

                    elif row["status"] == "success":
                        successful_logins += 1

    except FileNotFoundError:
        print("[ERROR] sample_logs.csv was not found.")
        return

    print(f"\nTotal events analyzed: {total_events}")
    print(f"Successful logins: {successful_logins}")

    print("\n--- SECURITY ALERTS ---")

    alerts_found = 0

    for ip_address, attempts in failed_attempts.items():
        if len(attempts) >= FAILED_LOGIN_THRESHOLD:
            alerts_found += 1

            print("\n[HIGH] Suspicious login activity detected")
            print(f"Source IP: {ip_address}")
            print(f"Failed attempts: {len(attempts)}")
            print(f"Detection threshold: {FAILED_LOGIN_THRESHOLD}")

    if alerts_found == 0:
        print("No suspicious login patterns detected.")

    print(f"\nTotal alerts generated: {alerts_found}")
    print("=" * 55)
    print("Analysis complete.\n")


if __name__ == "__main__":
    analyze_logs()

