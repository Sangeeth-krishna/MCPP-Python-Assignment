
def fact(n):
   j = 1
   for i in range(1, n + 1):
        j = j * i
   return j
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False   
    return True
def reverse_num(num):
    text = str(num)
    flipped = text[::-1]
    return int(flipped)
