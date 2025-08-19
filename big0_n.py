def sum_numbers(n):
    iteration = 0
    for i in range(1,n+1):
        sum += 1
        iteration +=1
    print(f"totatl iteration takes for {n} numbers: {iteration} and sum = {sum}")
sum_numbers(2)
sum_numbers(20)
sum_numbers(200)
import time
start = time.time()
sum_numbers(5000)
end = time.time()
print(f"time taken {end - start}")