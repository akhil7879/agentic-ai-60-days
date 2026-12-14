import sys

def main():
    print("Hello, Agentic AI! Day 1 shuru.")
    print("Python version:", sys.version.split()[0])
    in_venv = sys.prefix != sys.base_prefix
    print("Virtual env active:", in_venv)

if __name__ == "__main__":
    main()