def progress_bar(current, total):

    bar_length = 20

    filled = int(bar_length * current / total)

    bar = "●" * filled + "○" * (bar_length - filled)

    return f"{bar} {current}/{total}"