import argparse

def main():
    parser = argparse.ArgumentParser(prog="napo", description="Napoleon orchestration scaffold")
    parser.add_argument("--version", action="version", version="0.1.0")
    parser.parse_args()
