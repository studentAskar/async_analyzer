import asyncio
from log_parser import log_generator
from analyzer import LogAnalyzer
from decorators import log_call, measure_time_async


@log_call
@measure_time_async
async def async_read_logs(file_path):
    analyzer = LogAnalyzer()

    for line in log_generator(file_path):
        analyzer.process_line(line)

    print("Асинхронная статистика:", analyzer.get_stats())
