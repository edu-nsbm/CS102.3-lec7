def main() -> None:
    no_of_students: int = 10

    count: int = 1

    n_pass: int = 0
    n_fail: int = 0
    n_distinction: int = 0

    total: float = 0

    lowest_mark: float = 0
    highest_mark: float = 0

    while count <= no_of_students:
        curr_student_marks: float = float(input(f"\nEnter student {count}'s marks: "))

        if curr_student_marks >= 0 and curr_student_marks <= 100:
            total += curr_student_marks

            if curr_student_marks < 50:
                n_fail += 1
            elif curr_student_marks < 75:
                n_pass += 1
            else:
                n_distinction += 1

            if curr_student_marks < lowest_mark:
                lowest_mark = curr_student_marks

            if curr_student_marks > highest_mark:
                highest_mark = curr_student_marks

            count += 1

        else:
            print("Invalid marks! Retry!")

    avarage: float = total / no_of_students

    print(
        f"\n{no_of_students = }, "
        f"\n{n_pass = }, \n{n_fail = }, \n{n_distinction = }, "
        f"\n{lowest_mark = }, \n{highest_mark = }, "
        f"\n{total = }, \n{avarage = }"
    )


if __name__ == "__main__":
    main()
