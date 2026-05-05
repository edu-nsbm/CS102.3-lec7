def main() -> None:
    n_low_deposits: int = 0
    n_high_deposits: int = 0
    n_medium_deposits: int = 0

    total: float = 0
    avarage: float = 0

    for count in range(1, 11):
        curr_deposit: float = float(input(f"Enter deposit {count}'s amount: "))

        total += curr_deposit

        if curr_deposit < 5_000:
            n_low_deposits += 1
        elif curr_deposit >= 5_000 and curr_deposit <= 20_000:
            n_medium_deposits += 1
        else:
            n_high_deposits += 1

    avarage = total / 10

    print(
        f"\n{total = }, \n{avarage = },  \n\n{n_low_deposits = }, \n{n_medium_deposits = }, \n{n_high_deposits = }"
    )


if __name__ == "__main__":
    main()
