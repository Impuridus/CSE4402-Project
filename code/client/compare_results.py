import pandas as pd
import matplotlib.pyplot as plt

files = {
    "Ubuntu": "client_results.csv",
    "Red Hat": "rhel_client_results.csv",
    "Windows": "windows_client_results.csv",
    "FreeBSD": "freebsd_client_results.csv"
}

results = []

for os_name, filename in files.items():
    data = pd.read_csv(filename).tail(5)

    successful = data["Success"].astype(str).str.lower().eq("true")
    response_times = data.loc[successful, "Response Time (ms)"]

    results.append({
        "Operating System": os_name,
        "Attempts": len(data),
        "Successful": successful.sum(),
        "Success Rate (%)": successful.mean() * 100,
        "Average (ms)": response_times.mean(),
        "Median (ms)": response_times.median(),
        "Minimum (ms)": response_times.min(),
        "Maximum (ms)": response_times.max()
    })

summary = pd.DataFrame(results)

print(summary.to_string(index=False))

summary.to_csv("os_comparison.csv", index=False)

summary.plot(
    x="Operating System",
    y=["Average (ms)", "Median (ms)"],
    kind="bar",
    figsize=(10, 6)
)

plt.title("TCP Response Time Across Operating Systems")
plt.ylabel("Response Time (ms)")
plt.xlabel("Operating System")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("os_comparison.png", dpi=300)
plt.show()