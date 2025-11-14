# embedded_counters.py
import time

def now_ns() -> int:
    return time.perf_counter_ns()

def ns_to_ms(ns: int) -> float:
    return ns / 1_000_000.0

class PerfCounters:
    def __init__(self):
        self.route_find_total_ns = 0

    def add_route_time(self, delta_ns: int):
        self.route_find_total_ns += delta_ns

    def summary(self) -> str:
        return f"TOTAL route-finding time: {ns_to_ms(self.route_find_total_ns):.3f} ms"
