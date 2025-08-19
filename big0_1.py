def sum_number(n):
    iteration = 0
    print("the sum upto number entered by user is: ")
    sum = n*(n+1)/2
    iteration +=1
    print(f"totatl iteration takes for {n} numbers: {iteration} and sum = {sum}")
sum_number(2)
sum_number(20)
sum_number(200)
import time
start = time.time()
sum_number(500000000000000000000000000000000000000000000000000000000000000)
end = time.time()
print(f"time taken {end - start}")