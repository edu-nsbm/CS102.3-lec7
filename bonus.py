# An aircraft manufacturer is designing a new passenger aircraft consists with 4 jet engines.
#
# They need a system to help pilots to identify an engine failure during cruising according to 3 parameters for each engine.
#   - Parameter: If thrust is less than or equal to 3_000 kN -> "LOW THRUST ISSUE"
#   - Parameter: Fuel inlet is openned or closed
#   - Parameter: Airflow is less than or equal to 120kg s-1  -> "AIRFLOW ISSUE"
#
# Design the warning system, that display which engines having which issues.

# FIND A WAY TO PRINT ALL THE ISSUES AT THE END


def main() -> None:

    for n_engine in range(1, 5):
        print(f"{n_engine}")

        thrust: float = float(input("\n\nEnter thrust (in kN): "))
        fuel_inlet: int = int(input("Enter if fuel inlet is opened = 1 | closed = 0: "))
        airflow: float = float(input("Enter airflow (in kg/2): "))

        print(f"\n{n_engine} Report:")
        if thrust <= 3_000:
            print("    LOW THRUST ISSUE!")

        if fuel_inlet != 1:
            print("    FUEL INTEL CLOSED!")

        if airflow < 120:
            print("    AIRFLOW ISSUE!")


if __name__ == "__main__":
    main()
