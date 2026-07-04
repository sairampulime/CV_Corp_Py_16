#Convert this regular function into a lambda: def even(n): return n % 2 == 0
even=lambda x: x if x%2==0 else None
print(even(2))