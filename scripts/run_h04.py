"""Compatibility entry point for the H04 pilot."""
import sys

from run_benchmarks import main

if __name__ == "__main__":
    main(["--cases", "H04", *sys.argv[1:]])
