import pandas as pd

files = {
    "Ubuntu": "ubuntu_baseline.csv",
    "Red Hat": "rhel_results.csv",
    "Windows": "windows_results.csv",
    "FreeBSD": "freebsd_results.csv"
}

results = []

for os_name, filename in files.items():
    data = pd.read_csv(filename)
    pending = data.iloc[:, 1]

    results.append({
        "Operating System": os_name,
        "Samples": len(pending),
        "Average Pending": pending.mean(),
        "Maximum Pending": pending.max(),
        "Nonzero Samples": (pending > 0).sum()
    })

summary = pd.DataFrame(results)

print(summary.to_string(index=False))
summary.to_csv("queue_comparison.csv", index=False)