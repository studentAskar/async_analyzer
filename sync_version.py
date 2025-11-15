import time
from analyzer import LogAnalyzer
from log_parser import log_generator
from decorators import measure_time


@measure_time
def sync_read_logs(file_path):
    analyzer = LogAnalyzer()

    for line in log_generator(file_path):
        analyzer.process_line(line)

    print("Синхронная статистика:", analyzer.get_stats())
