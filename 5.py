
def calculate_sum(numbers):
    total = 0

    for item in numbers:
        if type(item) == int or type(item) == float:
            total += item

    print("Total Sum:", total)


my_list = [10, "apple", 20, True, 5]

calculate_sum(my_list)
