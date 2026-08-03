from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time
import csv
import os

def start_monitoring(path):
    event_handler = MonitorHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

def log_event(event_type, file_path):
    folder = os.path.basename(os.path.dirname(file_path))
    filename = os.path.basename(file_path)
    extension = os.path.splitext(filename)[1]
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    csv_file = "dataset/behavior_dataset.csv"
    file_exists = os.path.isfile(csv_file)
    with open(csv_file, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Event",
                "Folder",
                "Filename",
                "Extension"
            ])
        writer.writerow([
            timestamp,
            event_type,
            folder,
            filename,
            extension
        ])
class MonitorHandler(FileSystemEventHandler):
    pass
    def on_created(self, event):
        print(f"Created : {event.src_path}")
        log_event("Created", event.src_path)
    def on_modified(self, event):
        print(f"Modified : {event.src_path}")
        log_event("Modified", event.src_path)
    def on_deleted(self, event):
        print(f"Deleted : {event.src_path}")
        log_event("Deleted", event.src_path)
    def on_moved(self, event):
        print(f"Renamed : {event.src_path} -> {event.dest_path}")
        log_event("Renamed", event.dest_path)

