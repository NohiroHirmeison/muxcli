import sys

from .boot import start


def main():
    start()
    command = sys.argv[1] if len(sys.argv) > 1 else "status"
    print(f"muxcli {command}")


if __name__ == "__main__":
    main()
