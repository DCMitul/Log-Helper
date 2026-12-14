import argparse




arguments = argparse.ArgumentParser(
        prog='lghlp',
        description='Log Helper - Skim through logs the easy way.',
        epilog='Made by dcmitul.'
    )


arguments.add_argument(
    '--level',
    choices= ['DEBUG','INFO','WARN','ERROR'],
    help="The filter options to filter log lines by sorting them on level(s)",
    dest="lvl"
)


args = arguments.parse_args()
print(args)
