import argparse
from pathlib import Path




MAINPATH = Path(__file__).resolve().parent
RUNNINGPATH = Path.cwd()


arguments = argparse.ArgumentParser(
        prog='lghlp',
        description='Log Helper - Skim through logs the easy way.',
        epilog='Made by dcmitul.'
    )


arguments.add_argument(
    'file',
    default=False,
    help="The log file/location of the log file"
)

arguments.add_argument(
    '--level-error',
    action='store_true',
    default=False,
    help="Filters log lines which are at the ERROR level",
    dest="lvlerr"
)

arguments.add_argument(
    '--level-debug',
    action='store_true',
    default=False,
    help="Filters log lines which are at the DEBUG level",
    dest="lvldbg"
)

arguments.add_argument(
    '--level-info',
    action='store_true',
    default=False,
    help="Filters log lines which are at the INFO level",
    dest="lvlinf"
)

arguments.add_argument(
    '--level-warn',
    action='store_true',
    default=False,
    help="Filters log lines which are at the WARN/WARNING level",
    dest="lvlwarn"
)

arguments = arguments.parse_args()


if arguments.lvldbg:
    print("Will filter debug logs")

if arguments.lvlinf:
    print("Will filter info logs")

if arguments.lvlwarn:
    print("Will filter warn logs")

if arguments.lvlerr:
    print("Will filter error logs")


if ( ( Path(RUNNINGPATH / arguments.file).exists() or Path(arguments.file).exists() ) and Path(arguments.file).is_file() and Path(arguments.file).stat().st_size != 0 ) and Path(arguments.file).suffix == ".log":
    print("File accepted") 
else:
    print("File rejected")





