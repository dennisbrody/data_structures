# config.py
LOG_PATH_PRIMARY = "/var/log/ambulance_call_log.csv"
LOG_PATH_FALLBACK = "./ambulance_call_log.csv"


GRAPH_UNDIRECTED = True


COL_ALIASES = {
    "location_network": {
        # start/end nodes
        "src": {"from", "source", "src", "u", "start"},
        "dst": {"to", "target", "dst", "v", "end"},
        # single total time OR pieces we can sum
        "time": {"time", "travel_time", "travel seconds", "weight", "cost"},
        "traffic_delay": {"traffic_delay", "delay", "traffic delay"},
        "distance": {"distance"}  
    },
    "ambulance": {
        "amb_id": {"ambulance_id", "amb_id", "id", "ambulance", "ambulance number", "ambulance_number"},
        "staging": {"staging_location", "staging location", "staging", "home", "base"}
    },
    "calls": {
        "call_id": {"call_id", "call id", "id"},
        "priority": {"priority", "prio"},  
        "type": {"call_type", "call type", "type"},
        "location": {"location", "node", "dest", "call_location", "call location"},
        "received": {"received_time", "received", "timestamp", "time"}
    },
    "priorities": {
        "type": {"call_type", "call type", "type"},
        "priority": {"priority", "prio"}
    },
    "delays": {
        "priority": {"priority", "prio"},
        "type": {"call_type", "type"},
        "delay": {"delay", "delay_seconds", "seconds"}
    }
}
