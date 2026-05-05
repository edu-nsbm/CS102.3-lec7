def main() -> None:
    count: int = 1
    n_low_sales: int = 0
    n_high_sales: int = 0
    n_medium_sales: int = 0

    while count <= 10:
        curr_bill_amount: float = float(input(f"Enter the bill {count} amount: "))

        if curr_bill_amount < 1_000:
            n_low_sales += 1
        elif curr_bill_amount > 5_000:
            n_high_sales += 1
        else:
            n_medium_sales += 1

        count += 1

    print(f"{n_low_sales = }, \n{n_high_sales = }, \n{n_medium_sales = }")


if __name__ == "__main__":
    main()
