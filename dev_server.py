"""Development server with auto-reload on file changes."""

import sys
import time
import subprocess
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


class CodeReloadHandler(FileSystemEventHandler):
    """Handler for code file changes."""
    
    def __init__(self):
        self.process = None
        self.restart_app()
    
    def on_modified(self, event):
        """Restart app when Python files are modified."""
        if event.src_path.endswith('.py'):
            print(f"\n🔄 Detected change in: {event.src_path}")
            print("♻️  Restarting application...\n")
            self.restart_app()
    
    def restart_app(self):
        """Restart the main application."""
        if self.process:
            self.process.terminate()
            self.process.wait()
        
        self.process = subprocess.Popen(
            [sys.executable, "main.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            bufsize=1
        )
        
        # Print output in real-time
        def print_output():
            if self.process and self.process.stdout:
                for line in self.process.stdout:
                    print(line, end='')
        
        import threading
        threading.Thread(target=print_output, daemon=True).start()


def main():
    """Run development server with auto-reload."""
    print("=" * 60)
    print("🚀 Knowledge Chat - Development Mode")
    print("=" * 60)
    print("📝 Watching for file changes...")
    print("💡 Press Ctrl+C to stop\n")
    
    # Watch the src directory
    src_path = Path("src")
    
    event_handler = CodeReloadHandler()
    observer = Observer()
    observer.schedule(event_handler, str(src_path), recursive=True)
    observer.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down development server...")
        observer.stop()
        if event_handler.process:
            event_handler.process.terminate()
    
    observer.join()


if __name__ == "__main__":
    main()
