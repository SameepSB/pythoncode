def segregate_evens_and_odds(numbers):
    n = len(numbers)

    left = 0
    right = n - 1

    while right >= left:  # Move pointers until they cross.
        if numbers[right] % 2 == 0:
            tmp = numbers[right]
            numbers[right] = numbers[left]
            numbers[left] = tmp
            left += 1  # All values to the left of the left pointer will be even.
        else:
            right -= 1  # All values to the right of the right pointer will be odd.

    return numbers
