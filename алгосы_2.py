import time #подсчет затраченного времени для задания 4
t_start = time.perf_counter()

def calc_fib(n):
    if n <= 1:
        return n
    return calc_fib(n - 1) + calc_fib(n - 2)

def main():
    with open("input.txt", "r") as file:
        n = int(file.read())
    
    result = calc_fib(n)
    
    with open('output.txt', 'w') as file:
        file.write(str(result))

print("Время работы: %s секунд " % (time.perf_counter() - t_start))