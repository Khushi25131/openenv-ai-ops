def easy(action):
    return 1.0 if "error" in action else 0.0

def medium(action):
    return 1.0 if action in ["db_down", "memory_leak", "traffic_overload"] else 0.0

def hard(action):
    return 1.0 if action in ["restart_db", "restart_service", "scale_up"] else 0.0