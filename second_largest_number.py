import math;

numbers = [100, 100, 100, 100, 95];

# largest = numbers[0];
# second_largest = numbers[0];
largest = -math.inf;
second_largest = -math.inf;

for num in numbers:
    if num > largest:
        second_largest = largest;
        largest = num;
    elif num > second_largest and num != largest:
        second_largest = num;

print(f"the second largest number is {second_largest}.")