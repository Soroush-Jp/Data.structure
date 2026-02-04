# %%

# C_Queue  صف حلقوی

class C_Queue:
    def __init__(self, max):
        self.max = max
        self.list = [None] * max
        self.front = -1
        self.rear = -1

    def is_empty (self):
        return self.front == -1
    
    def is_full (self):
        return (self.rear +1) % len(self.list) == self.front
    
    def show_valid (self):
        if self.is_empty():
            print("CQueue is already empty! ")
        
        i = self.front 
        print(self.list[i])

        while i != self.rear :
            i = (i + 1) % len(self.list)
            print(self.list[i])
    
    def insert (self, data):
        if self.is_full():
            print ("Queue is full")
            return
        elif self.is_empty():
            self.front = 0
            self.rear = 0
            self.list[self.rear] = data
        else:
            self.rear += 1
            self.list[self.rear] = data
    
    def delete (self):
        if self.is_empty():
            print ("Queue is empty")
            return
        elif self.front == self.rear:
            data = self.list[self.front]
            self.front = -1
            self.rear = -1
            return data
        else:
            data = self.list[self.front]
            self.front =  (self.front + 1) % len (self.list)
            return data
