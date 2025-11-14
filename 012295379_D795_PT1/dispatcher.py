# dispatcher.py
import heapq
from typing import Callable, Dict, List, Tuple
from embedded_counters import now_ns, PerfCounters
from config import LOG_PATH_PRIMARY, LOG_PATH_FALLBACK

def _safe_log_path() -> str:
    import os
    p = LOG_PATH_PRIMARY
    try:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "a"):
            pass
        return p
    except Exception:
        return LOG_PATH_FALLBACK

_LOG_FILE = _safe_log_path()

def _append_dispatch_record(record: Dict):
    line = ",".join(f"{k}={v}" for k, v in record.items())
    with open(_LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def _delay_for(_call, _delays: Dict) -> float:
    return 0.0

def _route_str(path: List[str]) -> str:
    return "->".join(path)

def dispatch_all(
    graph,
    ambulances: List,
    calls: List,
    delays: Dict,
    route_fn: Callable,
    perf: PerfCounters
):
    pq: List[Tuple[int, int, object]] = []
    for call in calls:
        # lower priority number = higher priority; FIFO within same priority by received_order
        heapq.heappush(pq, (call.priority, call.received_order, call))

    dispatched = 0

    while pq:
        _, _, call = heapq.heappop(pq)
        best: Tuple[float, object, List[str], float] = None  # (total, amb, path, travel)

        for amb in ambulances:
            t0 = now_ns()
            path, travel_time = route_fn(graph, amb.staging_location, call.location)
            perf.add_route_time(now_ns() - t0)

            delay = _delay_for(call, delays)
            total = float(travel_time) + float(delay)

            if best is None or total < best[0]:
                best = (total, amb, path, float(travel_time))

        if best is None or best[0] == float("inf"):
            record = {
                "CallID": call.call_id,
                "CallType": call.call_type,
                "CallLocation": call.location,
                "SelectedAmbulance": "NONE",
                "Route": "",
                "TimeToLocationSeconds": float("inf"),
                "TravelSeconds": float("inf"),
                "DelaySeconds": 0.0,
            }
            _append_dispatch_record(record)
            continue

        total, amb, path, travel_time = best
        record = {
            "CallID": call.call_id,
            "CallType": call.call_type,
            "CallLocation": call.location,
            "SelectedAmbulance": amb.amb_id,
            "Route": _route_str(path),
            "TimeToLocationSeconds": round(total, 3),
            "TravelSeconds": round(travel_time, 3),
            "DelaySeconds": round(total - travel_time, 3),
        }
        _append_dispatch_record(record)

        # Reset ambulance location to staging and mark available 
        amb.current_location = amb.staging_location
        amb.available = True

        dispatched += 1

    return dispatched
