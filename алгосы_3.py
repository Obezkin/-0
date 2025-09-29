import time #подсчет затраченного времени для задания 4
t_start = time.perf_counter()

def fib_last_digit(n):
    n = n % 60 
    if n <= 1:
        return n
    
    a, b = 0, 1
    for i in range(2, n + 1):
        a, b = b, (a + b) % 10
    
    return b

with open("input.txt", "r") as f:
    n = int(f.read())

result = fib_last_digit(n)

with open("output.txt", "w") as f:
    f.write(str(result))

print("Время работы: %s секунд " % (time.perf_counter() - t_start))