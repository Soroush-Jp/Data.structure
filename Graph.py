# %%

# Graph  گراف


""" .استاد با توجه به اینکه من در سکشن سه شنبه بودم خط های گراف به ما تدریس نشد و گفتین که به علت کمبود زمان خودتون مطالعه کنید """

# BFS - Breath First Search  پیمایش سطحی 

def BFS (graph, start):
    queue = [start]
    visited = {start}
    
    while queue :
        vertex = queue.pop (0)

        for ne in graph [vertex]:
            if ne not in visited:
                visited.add (ne)
                queue.append (ne)
    
    return visited

# DFS - Depth First Search  پیمایش عمقی 

def DFS (graph, start, visited):
    visited [start] = True
    for ne in graph [start]:
        if not visited [ne]:
            DFS (graph, ne, visited)

# Search Sort 

def Sort1 (A):
    B = [] * len (A)
    for i in range (len (A)):
        min  = A[0]
        for j in range (1, len (A)):
            if A[j] < min :
                min = A [j]
                k = j 
        
        B [i] = min 
        A[k] = float ('inf')
    
    return B 

# Bubble sort 

def Bubble (A):
    for i in range (len (A) - 1):
        for j in range (len (A) - 1):
            if A[j] > A[j + 1]:
                A[j], A[j + 1], = A[j + 1] + A[j]

# Selection sort 

def Selection (A):
    for i in range (len (A) -1):
        min = A[i]
        k = i 
        for j in range (i + 1, len (A)):
            if min > A[j] :
                min = A[j]
                k = j 
        
        A[i], A[k] = A[k], A[i]


# merge 

def Merge (A): 
    if len (A) > 1 :
        mid = len (A) // 2
        left = A [ :mid]
        right = A [mid: ]
        Merge (left)
        Merge (right)
        
        i = k = j = 0
        while i < len (left) and j < len (right):
            if left [i] < right [j]:
                A [k] = left [i]
                i += 1
                k += 1
            
            else :
                A [k] = right [j]
                j += 1
                k += 1
        
        while i < len (left) :
            A [k] = left [i]
            k += 1
            i += 1
        
        while j < len [right]:
            A [k] = right [j]
            k += 1
            j += 1

# Quick sort 


def partition (A, low, high):
    pivot = A [high]
    i = low - 1
    for j in range (low, high):
        if A [j] < pivot :
            i += 1 
            A [i], A [j] = A [j], A[i]
    
    A [i + 1], A [high] = A [high], A [i + 1]
    return i + 1

def Quick (A, low, high):
    if len (A) > 1 :
        pi = partition (A, low, high)
        Quick (A, low, high)
        Quick (A, pi + 1, high)