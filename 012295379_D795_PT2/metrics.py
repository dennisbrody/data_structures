# metrics.py
def print_run_summary(algorithm_name: str, calls_dispatched: int, route_time_summary: str):
    print(f"Algorithm: {algorithm_name.upper()} | Calls dispatched: {calls_dispatched} | {route_time_summary}")
