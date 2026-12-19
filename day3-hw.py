# 1. Armstrong Number
def armstrong():
    num = int(input())
    order = len(str(num))
    total = 0
    temp = num
    while temp > 0:
        digit = temp % 10
        total += digit ** order
        temp //= 10
    if total == num:
        print("Armstrong number")
    else:
        print("Not a Armstrong number")
#armstrong()

# 2. Prime Number
def prime():
    num = int(input())
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    if count == 2:
        print("Prime number")
    else:
        print("Not a prime number")
#prime()

# 3. Happy Number
def happy():
    num = int(input())
    count = 0

    while num != 0 and count < 100:
        total = 0
        temp = num

        while temp > 0:
            digit = temp % 10
            total += digit ** 2
            temp //= 10

        num = total
        count += 1

    if num == 1:
        print("Happy number")
    else:
        print("Not a happy number")
#happy()

# 4. Neon Number
def neon():
    num = int(input())
    n = num * num
    total = 0
    temp = n

    while temp > 0:
        digit = temp % 10
        total += digit
        temp //= 10

    if total == num:
        print("Neon number")
    else:
        print("Not a neon number")
#neon()

# 5. Perfect Number
def perfect():
    num = int(input())
    sum = 0

    for i in range(1, num):
        if num % i == 0:
            sum += i

    if sum == num:
        print("Perfect number")
    else:
        print("Not a perfect number")
#perfect()

# 6. Abundant Number
def abundant():
    num = int(input())
    sum = 0

    for i in range(1, num):
        if num % i == 0:
            sum += i

    abundant_num = sum - num

    if sum > num:
        print("Abundant number")
    else:
        print("Not an abundant number")
#abundant()

# 7. Sorting
def sorting():
    lst = [5, 2, 8, 1, 9, 3]

    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] > lst[j]:
                lst[i], lst[j] = lst[j], lst[i]

    print(lst)
#sorting()