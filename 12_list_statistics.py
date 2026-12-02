
def find_largest(arr):
    large=arr[0]
    for i in arr:
        if i>large:
            large=i
    return large
def find_smallest(arr):
    small=arr[0]
    for i in arr:
        if i<small:
            small=i
    return small
def calculate_average(arr):
    total=0
    for i in range(len(arr)):
        total=total+arr[i]
    avg=total/len(arr)
    return avg
arr=[]
n=int(input("Enter the number of inputs: "))
if n <= 0:
    print("Please enter a positive number.")
else:
    print(f"Enter the {n} numbers: ")
    for i in range(n):
        num=int(input(f"Enter the {i+1} numbers: "))
        arr.append(num)
    print("The largest number is: ",find_largest(arr))
    print("The smallest number is: ",find_smallest(arr))
    print("Average of the numbers: ",calculate_average(arr))
