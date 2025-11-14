# main.py (PT2 - Bellman-Ford)
from data_loader import load_all
from embedded_counters import PerfCounters
from dispatcher import dispatch_all
from metrics import print_run_summary
from bellman_ford import shortest_path as bellman_ford_sp

def main():
    # Use Bellman-Ford in PT2
    algo_name = "bellman_ford"
    route_fn = bellman_ford_sp

    graph, ambulances, calls, delays = load_all()
    perf = PerfCounters()

    calls_dispatched = dispatch_all(
        graph=graph,
        ambulances=ambulances,
        calls=calls,
        delays=delays,
        route_fn=route_fn,
        perf=perf,
    )

    print_run_summary(algo_name, calls_dispatched, perf.summary())

if __name__ == "__main__":
    main()