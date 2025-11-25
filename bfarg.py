import argparse

def get_input() -> str:
    parser = argparse.ArgumentParser(description='BrainFuck interpreter')
    parser.add_argument('filename', type=str, nargs='?', help='enter input file')
    args = parser.parse_args()
    return args.filename
