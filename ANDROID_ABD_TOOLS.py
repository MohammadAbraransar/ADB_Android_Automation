import subprocess
import sys


def run_adb_command(command):
    """Run an ADB command and return its output."""
    try:
        result = subprocess.run(
            ["adb"] + command,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()

    except FileNotFoundError:
        print("❌ ADB was not found.")
        print("Make sure Android Platform Tools are installed and ADB is in PATH.")
        return None

    except subprocess.CalledProcessError as e:
        print("❌ ADB command failed:")
        print(e.stderr.strip())
        return None


def check_adb():
    """Check whether an authorized Android device is connected."""
    output = run_adb_command(["devices"])

    if output is None:
        return False

    lines = output.splitlines()

    for line in lines[1:]:
        parts = line.split()

        if len(parts) >= 2 and parts[1] == "device":
            return True

    return False


def get_devices():
    """Return a list of connected Android devices."""
    output = run_adb_command(["devices"])

    if output is None:
        return []

    devices = []

    for line in output.splitlines()[1:]:
        parts = line.split()

        if len(parts) >= 2:
            devices.append({
                "id": parts[0],
                "status": parts[1]
            })

    return devices


def tap(x, y):
    """Tap the Android screen at the specified coordinates."""
    if not check_adb():
        print("❌ No authorized Android device connected.")
        return False

    print(f"👆 Tapping at ({x}, {y})...")

    result = run_adb_command([
        "shell",
        "input",
        "tap",
        str(x),
        str(y)
    ])

    if result is not None:
        print("✅ Tap completed.")
        return True

    return False


def swipe(x1, y1, x2, y2, duration=500):
    """Swipe from one screen coordinate to another."""
    if not check_adb():
        print("❌ No authorized Android device connected.")
        return False

    print(f"👉 Swiping from ({x1}, {y1}) to ({x2}, {y2})...")

    result = run_adb_command([
        "shell",
        "input",
        "swipe",
        str(x1),
        str(y1),
        str(x2),
        str(y2),
        str(duration)
    ])

    if result is not None:
        print("✅ Swipe completed.")
        return True

    return False


def type_text(text):
    """Type text into the currently focused Android input field."""
    if not check_adb():
        print("❌ No authorized Android device connected.")
        return False

    # ADB uses %s to represent spaces.
    text = text.replace(" ", "%s")

    print(f"⌨️ Typing: {text}")

    result = run_adb_command([
        "shell",
        "input",
        "text",
        text
    ])

    if result is not None:
        print("✅ Text entered.")
        return True

    return False


def press_key(key):
    """Press an Android key using its keycode."""
    if not check_adb():
        print("❌ No authorized Android device connected.")
        return False

    print(f"🔘 Pressing key: {key}")

    result = run_adb_command([
        "shell",
        "input",
        "keyevent",
        str(key)
    ])

    if result is not None:
        print("✅ Key pressed.")
        return True

    return False


def take_screenshot(filename="screenshot.png"):
    """Take a screenshot and save it on the computer."""
    if not check_adb():
        print("❌ No authorized Android device connected.")
        return False

    print("📸 Taking screenshot...")

    try:
        with open(filename, "wb") as file:
            result = subprocess.run(
                ["adb", "exec-out", "screencap", "-p"],
                stdout=file,
                stderr=subprocess.PIPE
            )

        if result.returncode == 0:
            print(f"✅ Screenshot saved as: {filename}")
            return True

        print("❌ Screenshot failed.")
        print(result.stderr.decode(errors="ignore"))
        return False

    except Exception as e:
        print(f"❌ Error taking screenshot: {e}")
        return False


def show_devices():
    """Display connected Android devices."""
    devices = get_devices()

    if not devices:
        print("❌ No Android devices detected.")
        return

    print("\n📱 Connected Android devices:")

    for device in devices:
        status = device["status"]

        if status == "device":
            symbol = "✅"
        elif status == "unauthorized":
            symbol = "⚠️"
        else:
            symbol = "❌"

        print(f"{symbol} {device['id']} - {status}")


def main():
    print("=" * 45)
    print("       Android ADB Tools")
    print("=" * 45)

    show_devices()

    if not check_adb():
        print("\n🚫 No authorized Android device available.")
        print("Enable USB debugging and authorize this computer.")
        return

    print("\n1. Tap screen")
    print("2. Swipe screen")
    print("3. Type text")
    print("4. Press Android key")
    print("5. Take screenshot")
    print("6. Show devices")
    print("0. Exit")

    choice = input("\nChoose an option: ").strip()

    if choice == "1":
        x = int(input("Enter X coordinate: "))
        y = int(input("Enter Y coordinate: "))
        tap(x, y)

    elif choice == "2":
        x1 = int(input("Start X: "))
        y1 = int(input("Start Y: "))
        x2 = int(input("End X: "))
        y2 = int(input("End Y: "))
        duration = int(input("Duration in milliseconds [500]: ") or "500")
        swipe(x1, y1, x2, y2, duration)

    elif choice == "3":
        text = input("Enter text: ")
        type_text(text)

    elif choice == "4":
        print("\nCommon Android keycodes:")
        print("HOME = 3")
        print("BACK = 4")
        print("APP_SWITCH = 187")
        print("ENTER = 66")
        print("POWER = 26")

        key = input("Enter keycode: ")
        press_key(key)

    elif choice == "5":
        filename = input("Screenshot filename [screenshot.png]: ").strip()
        if not filename:
            filename = "screenshot.png"

        take_screenshot(filename)

    elif choice == "6":
        show_devices()

    elif choice == "0":
        print("👋 Exiting...")

    else:
        print("❌ Invalid option.")


if __name__ == "__main__":
    main()