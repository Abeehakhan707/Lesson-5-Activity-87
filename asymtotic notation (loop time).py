def myfunction(n):
    
    for i in range(0, n + 1):
        print("First Loop")

    j = 1
    while j <= n + 1:
        print("Second Loop", j)
        j = j * 2

    for i in range(0, 100):
        print("Third Loop")


def print_time_complexity():
    print("Time Complexity Analysis:\n")

    print("First Loop Time Complexity  : O(n)")
    print("Second Loop Time Complexity : Grows very fast (much fewer steps than n)")
    print("Third Loop Time Complexity  : O(1)")

    print("\nOverall Time Complexity: O(n)")

print_time_complexity()
