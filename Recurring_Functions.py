# Recurring Functions   توابع بازگشتی   

def rec (n):
    if True  :   # condition
        return   # value 
    return    # defintion 

# e.g 1
def fact (n):
    if n == 0:    # condition 
        return 1     # value 
    return fact (n-1) * n    #  defintion 

# # e.g 2

def mul (a, b):
    if b == 0 :    # condition    
        return 0     # value    
    return mul(a, b - 1) + a    # defintion    

# e.g 3 

def div (a, b):
    if a < b  :    
        return 0 
    return div (a - b, b) + 1 

# e.g 4 

def fib (n): 
    if n == 1 or n == 2 :    
        return 1 
    return fib (n - 1) + fib (n - 2)

#چون هر شاخه به دو قسمت میشه   order (2^n) 

