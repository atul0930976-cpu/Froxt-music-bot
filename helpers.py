def format_duration(seconds):
    m, s = divmod(seconds, 60)
    return f"{m}:{s:02d}"