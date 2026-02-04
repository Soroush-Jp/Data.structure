# %%

# linked list   لیست پیوندی 

class Node :
    def __init__ (self, data):
        
        self.data = data
        self.next = None

class Linked_List :
    def __init__ (self):
        self.head = None
    
     # Insert methods 

    def insert_first (self, data):
        if self.head is None :
            self.head = Node (data)      # list is empty 
            return
        
        else :
            new_node = Node (data)  
            new_node.next = self.head 
            self.head = new_node
            return

    def insert_last (self, data):
        if self.head is None :         # list is empty
            self.head  = Node (data)
            return
        
        else :
            new_node = Node (data)
            copy = self.head
            while copy.next :
                copy = copy.next
            
            copy.next = new_node
            return
    
    def insert_after (self, data, afterd):
        if self.head is None :
            print ("List is empty! ")
            return 
        
        else :
            copy = self.head
            flag = True
            while copy :
                if copy.data == data :
                    new_node = Node (afterd)
                    new_node.next = copy.next
                    copy.next = new_node
                    flag = False
                    break 
                
                else :
                    copy = copy.next
            
            if flag :
                print ("Not Found! ")
                return

    def insert_before (self, data, befored):
        if self.head is None :
            print ("List is empty! ")
            return 
        
        elif self.head.data == data :
            self.insert_first (befored)
            return
        
        else :
            copy = self.head
            flag = True
            while copy.next :
                if copy.next.data == data :
                    new_node = Node (befored)
                    new_node.next = copy.next
                    copy.next = new_node 
                    flag = False
                    break
                
                else :
                    copy = copy.next
            
            if flag :
                print ("Not Found! ")
                return
    
     # Delete methods

    def del_first (self):
        if self.head is None :
            print ("List is already empty! ")      # 0  elemnt
            return 
        
        else :
            copy = self.head
            self.head = copy.next
            del copy
            return
    
    def del_last (self):
            if self.head is None :
                print ("List is already empty! ")  # Error 0  elemnt
                return 
            
            elif self.head.next is None :
                self.del_first ()                  # Error 1 elemnt
                return
            
            else :
                copy = self.head
                while copy.next.next :
                    copy = copy.next
                
                del copy.next
                copy.next = None
    
    def del_after (self, data):   # At least needs 2 nodes
        if self.head is None :
            print ("List is already empty! ")      # Error  0  elemnt
            return

        elif self.head.next is None :
            print ("List has only one Node ! ")      # Error  1  elemnt
            return  

        else : 
            copy = self.head
            flag = True 
            while copy.next.next :
                if copy.data == data :
                    acopy = copy.next 
                    copy.next = acopy.next
                    del acopy
                    flag = False
                    break
                else :
                    copy = copy.next 

            if flag :
                print ("Not Found! ")                # Error  last  elemnt
                return
    
    def del_before (self, data):  # At least needs 3 nodes
        if self.head is None :
            print ("List is already empty! ")        # Error  0  elemnt
            return

        elif self.head.data ==  data :
            print ("Data is in the first Node! ")   # Error  data is in the first Node
            return
        
        elif self.head.next is None :
            print ("List has only one Node ! ")      # Error  1  elemnt
            return  
        
        elif  self.head.next.data == data : 
            self.del_first ()                       # data is in the second Node
            return
        
        elif self.head.next.next is None :
            print ("List has only two nodes! ")     # Error 2 elemnts
            return 
        
        copy = self.head
        flag = True 
        while copy.next.next.next :
            if copy.next.next.data == data :
                acopy = copy.next 
                copy.next = acopy.next 
                del acopy 
                flag = False
                break 
            
            else :
                copy = copy.next
        
        if flag : 
            print ("Not Found! ")
            return

    def del_x (self, data):
        if self.head is None :
            print ("List is already empty! ")    # Error O elemnt 
            return

        elif self.head.data == data :
            self.del_first ()                    # Error 1 elemnt
            return

        else :
            copy = self.head 
            flag = True
            while copy.next :
                if copy.next.data == data :
                    acopy = copy.next
                    copy.next = acopy.next
                    del acopy
                    flag = False 
                    break
                
                else : 
                    copy = copy.next
            
            if flag :
                print ("Not Found! ")
                return
    
    def del_all (self) :
        while self.head :
            self.del_first () 

        
    def show (self):
        if self.head is None :
            print ("List is empty! ")
            return 

        else :
            copy = self.head
            while copy :
                print (copy.data, end= " ")
                copy = copy.next
