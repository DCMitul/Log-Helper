import argparse




arguments = argparse.ArgumentParser(
        prog='lghlp',
        description='Log Helper - Skim through logs the easy way.',
        epilog='Made by dcmitul.'
    )


arguments = argparse.ArgumentParser(
        prog='Log Helper',
        description='Skim through logs the easy way.',
        epilog='Made by dcmitul.'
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

args = arguments.parse_args()
print(args)
