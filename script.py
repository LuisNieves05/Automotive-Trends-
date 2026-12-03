"""Regenerate the tables, plots, and terminal results for all three questions."""

import q2_vehicle_classes
import q4_horsepower
import q5_acceleration


def main():
    q2_vehicle_classes.main()
    print()
    q4_horsepower.main()
    print()
    q5_acceleration.main()


if __name__ == '__main__':
    main()
