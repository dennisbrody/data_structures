# main.py 
from data_loader import load_all
from embedded_counters import PerfCounters
from dispatcher import dispatch_all
from metrics import print_run_summary
from dijkstra import shortest_path as dijkstra_sp

def main():
    # Always use Dijkstra in PT1
    algo_name = "dijkstra"
    route_fn = dijkstra_sp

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
