import json
import os
import random
from datetime import datetime

class DisasterLogger:
    def __init__(self, base_dir="lab_2/disaster_logs"):
        self.base_dir = base_dir
        self.json_dir = os.path.join(base_dir, "json")
        self.txt_dir = os.path.join(base_dir, "txt")
        self.reports_dir = os.path.join(base_dir, "reports")
        
        # Ensure directory structure exists
        for directory in [self.json_dir, self.txt_dir, self.reports_dir]:
            os.makedirs(directory, exist_ok=True)

    def log_event(self, event_data):
        """Saves event data in both JSON and TXT formats."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        event_id = f"EVT_{timestamp}_{random.randint(1000, 9999)}"
        event_data["event_id"] = event_id
        event_data["timestamp"] = datetime.now().isoformat()

        # 1. Export as JSON (Structured data)
        json_path = os.path.join(self.json_dir, f"{event_id}.json")
        with open(json_path, 'w') as f:
            json.dump(event_data, f, indent=4)

        # 2. Export as TXT (Detailed report)
        txt_path = os.path.join(self.txt_dir, f"{event_id}.txt")
        self._write_txt_report(txt_path, event_data)
        
        return event_id

    def _write_txt_report(self, path, data):
        """Creates the human-readable TXT format mentioned in the README."""
        with open(path, 'w') as f:
            f.write("🚨 DISASTER EVENT DETECTED 🚨\n")
            f.write(f"Event ID: {data['event_id']}\n")
            f.write(f"Type: {data['type']}\n")
            f.write(f"Location: {data.get('location', 'Unknown')}\n")
            f.write(f"Severity: {data['severity']} ({data['damage_pct']}%)\n")
            f.write(f"Affected Area: {data['affected_area']} km²\n")
            f.write(f"Casualties: {data['casualties']}\n")

    def generate_summary_report(self, all_events):
        """Generates the 'Report Summary' with statistics and breakdown."""
        report_path = os.path.join(self.reports_dir, f"summary_{datetime.now().strftime('%Y%m%d')}.txt")
        
        total_casualties = sum(e['casualties'] for e in all_events)
        avg_damage = sum(e['damage_pct'] for e in all_events) / len(all_events) if all_events else 0
        
        with open(report_path, 'w') as f:
            f.write("DISASTER EVENT LOG REPORT\n")
            f.write("="*70 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Events: {len(all_events)}\n\n")
            f.write("SUMMARY STATISTICS\n")
            f.write(f"Total Casualties: {total_casualties}\n")
            f.write(f"Average Damage: {avg_damage:.1f}%\n")