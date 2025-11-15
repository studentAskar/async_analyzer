from collections import Counter


class LogAnalyzer:

    def __init__(self):
        self.counter = Counter()

    def process_line(self, line: str):
        if "ERROR" in line:
            self.counter["ERROR"] += 1
        elif "WARNING" in line:
            self.counter["WARNING"] += 1
        elif "INFO" in line:
            self.counter["INFO"] += 1

    def get_stats(self):
        return dict(self.counter)
