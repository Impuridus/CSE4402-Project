import pandas as pd
import matplotlib.pyplot as plt


def load_results(filename):
    data = pd.read_csv(filename)
    return data

def analyze_results(data):
    print("===== Experiment Results =====")

    print("Total measurements:", len(data))

    print("Maximum pending connections:",
          data["Pending Connections"].max())

    print("Average pending connections:",
          data["Pending Connections"].mean())

    counters = [
        "SYN Cookies Sent",
        "SYN Cookies Received",
        "SYN Cookies Failed",
        "Listen Overflows",
        "Listen Drops"
    ]

    for counter in counters:
        change = data[counter].iloc[-1] - data[counter].iloc[0]
        print(counter + ":", change)

def create_graphs(data):
    timestamps = pd.to_datetime(data["Timestamp"])

    elapsed_time = (
        timestamps - timestamps.iloc[0]
    ).dt.total_seconds()

    plt.figure(figsize=(10, 5))

    plt.plot(
        elapsed_time,
        data["Pending Connections"],
        color="blue",
        label="Pending Connections"
    )

    plt.xlabel("Elapsed Time (Seconds)")
    plt.ylabel("Number of Pending Connections")
    plt.title("TCP Pending Connections Over Time")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig("pending_connections.png")
    plt.show()

def identify_queue_behavior(before, after, new_request):

    if not before or len(before) != len(after):
        return "Inconclusive"

    if set(before) == set(after) and new_request not in after:
        return "Consistent with drop-tail"

    if set(before[1:] + [new_request]) == set(after):
        return "Consistent with drop-head"

    if new_request in after:
        return "Other eviction policy - more trials needed"

    return "Inconclusive"

if __name__ == "__main__":
    data = load_results("ubuntu_baseline.csv")

    analyze_results(data)

    create_graphs(data)