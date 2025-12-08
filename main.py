import time
import csv
import draw
TARGET_BPM = 126
DATA_COUNTS = 50

def collect_data(bpm, count):
    interval = 60 / bpm
    input("Press Enter to start data collection...")

    print("Collecting data...")
    timestamps = []

    for i in range(count):
        if i == 0:
            pass
        else:
            input()
        t = time.time()
        timestamps.append(t)
        print(f"Recorded timestamp {i + 1}: {t:.3f} seconds")
    print("Data collection complete.")

    start_time = timestamps[0]
    raw_errors = [(timestamps[i] - start_time) - i * interval for i in range(count)]
    avg_error = sum(raw_errors) / count
    corrected_errors = [(error - avg_error) * 1000 for error in raw_errors]
    return corrected_errors

if  __name__ == "__main__":
    print("This program collects your timing errors against a target BPM.")
    print("Just listen to a song and press Enter in time with the beat.")
    TARGET_BPM = int(input("Enter target BPM : "))
    DATA_COUNTS = int(input("Enter number of data points to collect : "))
    errors = collect_data(TARGET_BPM, DATA_COUNTS)
    with open("data.csv", "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerow([f"Error (ms), BPM: {TARGET_BPM}"])
        for error in errors:
            writer.writerow([f"{error:.3f}"])
    print("Errors saved to data.csv")
    draw.draw(errors)

