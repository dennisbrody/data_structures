# data_loader.py
import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from config import COL_ALIASES
from routing_graph import RoutingGraph

# ----- Models -----

@dataclass
class Ambulance:
    amb_id: str
    staging_location: str
    current_location: str
    available: bool = True

@dataclass
class Call:
    call_id: str
    priority: int
    call_type: str
    location: str
    received_order: int  



def _index_cols(header: List[str], wanted_sets: Dict[str, set]) -> Dict[str, str]:
    """Map canonical keys -> actual header name found (original casing), using lowercased matching."""
    lower = [h.strip().lower() for h in header]
    mapping: Dict[str, str] = {}
    for key, aliases in wanted_sets.items():
        found: Optional[str] = None
        for i, name in enumerate(lower):
            if name in aliases:
                found = header[i]  
                break
        if found:
            mapping[key] = found
    return mapping

def _to_float(x, default=0.0) -> float:
    try:
        return float(x)
    except Exception:
        return float(default)

def _to_int(x, default=0) -> int:
    try:
        return int(float(x))
    except Exception:
        return int(default)


# ----- Loaders -----

def load_graph(loc_file: str = "location_network.csv") -> RoutingGraph:
    """
    Builds a graph from CSV. Supports either:
      - a single total time column (e.g., 'Travel Time'), OR
      - separate columns ('Travel Time' and 'Traffic Delay') which are summed.
    Uses 'Start'/'End' (or aliases) for nodes.
    """
    g = RoutingGraph()
    p = Path(loc_file)
    if not p.exists():
        raise FileNotFoundError(f"Missing {loc_file}")

    with p.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        hdr_map = _index_cols(reader.fieldnames, COL_ALIASES["location_network"])

        src_c = hdr_map.get("src")
        dst_c = hdr_map.get("dst")
        time_c = hdr_map.get("time")
        traffic_c = hdr_map.get("traffic_delay")

        if not (src_c and dst_c):
            raise ValueError("location_network.csv must include Start/End (or equivalent) columns.")

        for row in reader:
            u = row[src_c].strip()
            v = row[dst_c].strip()

            
            if time_c and row.get(time_c, "").strip() != "":
                base_time = _to_float(row[time_c], 0.0)
            else:
                base_time = 0.0

            extra_delay = _to_float(row.get(traffic_c, 0.0), 0.0) if traffic_c else 0.0
            total_time = base_time + extra_delay

            
            if u and v:
                g.add_edge(u, v, total_time if total_time > 0 else base_time)

    return g


def load_ambulances(amb_file: str = "ambulance.csv") -> List[Ambulance]:
    p = Path(amb_file)
    if not p.exists():
        raise FileNotFoundError(f"Missing {amb_file}")

    ambulances: List[Ambulance] = []
    with p.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        hdr_map = _index_cols(reader.fieldnames, COL_ALIASES["ambulance"])
        id_c = hdr_map.get("amb_id")
        stg_c = hdr_map.get("staging")
        if not (id_c and stg_c):
            raise ValueError("ambulance.csv must have 'Ambulance Number' and 'Staging Location' (or equivalents).")
        for row in reader:
            amb_id = row[id_c].strip()
            staging = row[stg_c].strip()
            if amb_id and staging:
                ambulances.append(
                    Ambulance(amb_id=amb_id, staging_location=staging, current_location=staging, available=True)
                )
    return ambulances


def _load_type_to_priority_map(pri_file: str = "call_priority.csv") -> Dict[str, int]:
    """
    Reads `call_priority.csv` with columns like 'Call Type','Priority'
    Returns dict: type -> priority (int)
    """
    p = Path(pri_file)
    if not p.exists():
        return {}
    mapping: Dict[str, int] = {}
    with p.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        hdr_map = _index_cols(reader.fieldnames, COL_ALIASES["priorities"])
        t_c = hdr_map.get("type")
        pr_c = hdr_map.get("priority")
        if not (t_c and pr_c):
            return {}
        for row in reader:
            ctype = row[t_c].strip()
            prio = _to_int(row[pr_c], 999)
            if ctype:
                mapping[ctype] = prio
    return mapping


def load_calls(calls_file: str = "calls.csv", pri_file: str = "call_priority.csv") -> List[Call]:
    p = Path(calls_file)
    if not p.exists():
        raise FileNotFoundError(f"Missing {calls_file}")

    type_to_prio = _load_type_to_priority_map(pri_file)

    calls: List[Call] = []
    with p.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        hdr_map = _index_cols(reader.fieldnames, COL_ALIASES["calls"])
        id_c = hdr_map.get("call_id")
        prio_c = hdr_map.get("priority")  
        type_c = hdr_map.get("type")
        loc_c = hdr_map.get("location")
        rec_c = hdr_map.get("received")

        idx = 0
        for row in reader:
            call_id = row[id_c].strip() if id_c else str(idx + 1)
            call_type = row[type_c].strip() if type_c else ""
            location = row[loc_c].strip() if loc_c else ""

            
            priority = type_to_prio.get(call_type, _to_int(row.get(prio_c, 999), 999))

            received_order = idx if rec_c is None else idx 
            calls.append(Call(call_id, priority, call_type, location, received_order))
            idx += 1
    return calls


def load_all() -> Tuple[RoutingGraph, List[Ambulance], List[Call], Dict]:
    graph = load_graph()
    ambulances = load_ambulances()
    calls = load_calls()
    delays = {}  
    return graph, ambulances, calls, delays
