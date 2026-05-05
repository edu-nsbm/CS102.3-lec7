def main_sir() -> None: ...


def main_for() -> None:
    n_low_defect: int = 0
    n_high_defect: int = 0
    n_accepted: int = 0

    for count in range(1, 11):
        curr_prod_weight: float = float(
            input(f"Enter product {count}'s weight (in grams): ")
        )

        if curr_prod_weight < 99.5:
            n_low_defect += 1
        elif curr_prod_weight > 100.5:
            n_high_defect += 1
        else:
            n_accepted += 1

    print(f"{n_low_defect = }, \n{n_high_defect = }, \n{n_accepted = }")


def main() -> None:
    count: int = 1

    n_low_defect: int = 0
    n_high_defect: int = 0
    n_accepted: int = 0

    while count <= 10:
        curr_prod_weight: float = float(
            input("Enter current product weight (in grams): ")
        )

        if curr_prod_weight < 99.5:
            n_low_defect += 1
        elif curr_prod_weight > 100.5:
            n_high_defect += 1
        else:
            n_accepted += 1

        count += 1

    print(f"{n_low_defect = }, \n{n_high_defect = }, \n{n_accepted = }")


if __name__ == "__main__":
    main_for()
