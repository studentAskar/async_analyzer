from exceptions import InvalidLogFormatError


def log_generator(file_path):
    """
    Генератор построчного чтения лог-файла.
    """
    with open(file_path, "r") as f:
        for line in f:
            if not line.strip():
                continue
            if "ERROR" in line or "WARNING" in line or "INFO" in line:
                yield line.strip()
            else:
                raise InvalidLogFormatError(f"Некорректная строка лога: {line}")
