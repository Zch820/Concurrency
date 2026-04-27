import time

class Logger():
    def _save_logs(self, level, message, duration):
        with open("Logs.txt", "a") as file:
            file.write(F"[ {level} ] : {message} in {duration:.2f} seconds.\n")

    def start(self):
        self.start_duration = time.perf_counter()
    
    def end(self, level, message):
        start_duration = time.perf_counter()
        self.duration = start_duration - self.start_duration
        self._save_logs(level, message, self.duration)

