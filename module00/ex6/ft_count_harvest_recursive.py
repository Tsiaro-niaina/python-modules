def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))

    def helper(current_day: int) -> None:
        if current_day > days:
            print("Harvest time!")
            return
        print(f"Day {current_day}")
        helper(current_day + 1)
    helper(1)
