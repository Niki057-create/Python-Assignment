import psutil
import time

# Set the CPU usage threshold (in percent)
CPU_THRESHOLD = 80

def monitor_cpu():
    print("Monitoring CPU usage... (Press Ctrl+C to stop)")
    
    try:
        while True:
            cpu_usage = psutil.cpu_percent(interval=1)
            if cpu_usage > CPU_THRESHOLD:
                print(f"⚠️ Alert! CPU usage exceeds threshold: {cpu_usage}%")
            else:
                print(f"CPU usage is normal: {cpu_usage}%")
            time.sleep(1)  # Pause before checking again

    except KeyboardInterrupt:
        print("\n🛑 Monitoring stopped by user.")
    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    monitor_cpu()
