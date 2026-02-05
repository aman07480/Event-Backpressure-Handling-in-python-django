def should_throttle():
    load = get_system_load()
    queue = get_queue_size()

    if load["cpu"] > 80:
        return "delay"

    if queue > 1000:
        return "reject"

    if load["memory"] > 85:
        return "queue"

    return "accept"
