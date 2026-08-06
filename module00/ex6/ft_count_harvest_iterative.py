def ft_count_harvest_iterative() -> None:
    days = int(input("Days until harvest: "))
    i = days - 1
    while i >= 0:
        print(f"Day {days - i}")
        i -= 1
    else:
        print("Harvest time!")
