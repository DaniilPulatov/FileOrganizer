
from internal.sorting import timing
from internal.sorting import extensions as ext

import argparse


def execute() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=str, help="indicate target directory")
    parser.add_argument("-t", "--time", action="store_true", help="print current time")
    parser.add_argument("-d", "--dirs", action="store_true", help="print current time")
    args = parser.parse_args()
    
    if args.time:
        timing.sort_files(path=args.path, dirs=args.dirs)
    else:
        ext.sort_files(path=args.path, dirs=args.dirs)
    

if __name__ == "__main__":
    try:
        execute()
    except Exception as e:
        print(e)
