# Basic = 50GB
# Standard = 100GB
# Premium = 200GB


def main() -> None:

    p_basic_max: float = 50
    p_standard_max = 100
    p_premium_max = 200

    for n_customer in range(1, 11):
        c_name: str = input("Enter customer name: ")

        while True:
            c_package_type: str = input("Enter package type (basic, standard, premium): ")

            if c_package_type == "basic" or c_package_type == "standard" or c_package_type == "premium":
                break
            else: 
                print("\nInvalid Package Type! Retry... ")        

        while True:
            c_data_usage: float = float(input("Enter Data Usage: "))

            if c_data_usage >= 0:
                break
            else:
                print("\nInvalid Data Usage! Retry... ")

        extra_bill: float = 0

        if c_package_type == "basic" and c_data_usage > p_basic_max:
            extra_bill = 

        


if __name__ == "__main__":
    main()
