from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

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
    
class MonitorHandler(FileSystemEventHandler):
    pass
    def on_created(self, event):
        print(f"Created : {event.src_path}")
    def on_modified(self, event):
        print(f"Modified : {event.src_path}")
    def on_deleted(self, event):
        print(f"Deleted : {event.src_path}")
    def on_moved(self, event):
        print(f"Renamed : {event.src_path} -> {event.dest_path}")

