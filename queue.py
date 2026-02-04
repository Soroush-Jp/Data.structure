# %%

# Queue  صف

class Queue :
    def __init__ (self, max):
        self.list = [None] * max
        self.front = -1
        self.rear =-1

    
    def is_Empty (self):
        return self.front == -1
    
    def is_Full (self):
        return self.rear == len (self.list) -1 
    
    def insert (self, x):
        if self.is_Full ():
            print("Queue is full! ")
            return
        
        if self.front == -1:
            self.front += 1
            self.rear += 1
            self.list [self.rear] = x
            return
        
        self.rear +=1
        self.list [self.rear]  = x 
    
    def delete (self):
        if self.is_Empty():
            print("Queue is already empty! ")
            return
        
        if self.front == self.rear :
            k = self.list[self.rear]
            self.front = -1
            self.rear = -1
            return k 
        
        else :
            k = self.list[self.rear] 
            self.front +=1
            return k
        
    def show_valid (self):
        if self.is_Empty():
            print("Queue is already empty! ")
            return  
          
        print("Valid elements:")
        if self.rear >= self.front :
            for i in range (self.front , self.rear +1):
                print(self.list[i])
        
        else :
            for i in range (self.rear +1):

                print(self.list[i])
    
    def show_invalid (self):
        if self.is_Empty():
            print("Queue is empty! All elements are invalid.")
            return
            
        print("Invalid elements:")
        # Elements before front
        for i in range(self.front):
            if self.list[i] is not None:
                print(self.list[i])
        # Elements after rear
        for i in range(self.rear + 1, len(self.list)):
            if self.list[i] is not None:
                print(self.list[i])
    
    def find (self, x):
 
        if self.is_Empty() :
            print("Queue is empty! ")
            return
        
        i = self.front
        if self.list[i] == x:
            return i
        
        while i != self.rear :
            i = (i + 1) % len (self.list)
            if self.list[i] == x:
                return i
        
        else:
            print("Not found! ")
