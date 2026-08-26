import os
import subprocess

def check_adb_connected():
    try:
        result = subprocess.check_output(["adb", "devices"]).decode()
        return "device" in result and not "unauthorized" in result
    except Exception as e:
        print("Error checking ADB devices:", e)
        return False

def one_time_adb_action():
    if not check_adb_connected():
        print("🚫 No authorized Android device connected via ADB.")
        return

    print("✅ Device connected. Executing one-time action...")

    try:
        # Example 1: Single tap at (300, 500) on your screen
        os.system("adb shell input tap 300 500")

        # Example 2: Type text into current input field
        # os.system("adb shell input text 'HelloFromMyPC'")

        print("✅ Action completed. This will not repeat again.")
    except Exception as e:
        print("❌ Failed to run ADB command:", e)

if __name__ == "__main__":
    one_time_adb_action()
