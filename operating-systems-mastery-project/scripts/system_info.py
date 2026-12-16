"""Display basic host and Python runtime information."""
import platform
import sys
import os

def main():
    print("=== Basic System Information ===")
    print("Operating system:", platform.system())
    print("OS release:", platform.release())
    print("Machine:", platform.machine())
    print("Processor:", platform.processor() or "Not reported")
    print("Python version:", sys.version.split()[0])
    print("Logical CPU count:", os.cpu_count())

if __name__ == "__main__":
    main()
