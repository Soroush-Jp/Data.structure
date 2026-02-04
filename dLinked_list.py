#%% 

# dLinked list 

class dNode ():
    def __init__ (self, data):
        self.data = data
        self.next = None
        self.back = None
    

class dLinked_list ():
    def __init__ (self):
        self.head = None
    
     # Ins methods 
    
    def ins_first (self, data):
        if self.head is None :
            self.head = dNode (data)
            return 
        
        else :
            new_dnode = dNode (data)             # 1    
            new_dnode.next = self.head           # 2    
            self.head = new_dnode                # 3
            new_dnode.next.back = new_dnode       # 4
            return 
    
    def ins_last (self, data):
        if self.head is None :
            self.head = dNode (data)
            return
        
        else :
            copy = self.head                   # 1
            while copy.next :                  #| 2
                copy = copy.next               #| 
                                               #| 
            new_dnode = dNode (data)            # 3         
            copy.next = new_dnode               # 4
            new_dnode.back = copy               # 5
            return 
        
    def ins_after (self, data, afterd):
        if self.head is None :
            print ("List is empty! ")        # Error 0 element 
            return 
        
        else :
            copy = self.head
            flag = True 
            while copy.next :
                if copy.data == data :
                    if copy.next is None :       # Error 1 element or last node
                        self.ins_last (afterd) 
                        return
                    
                    else : 
                        new_dnode = dNode (afterd)   # 1
                        new_dnode.next = copy.next   # 2
                        copy.next = new_dnode        # 3
                        new_dnode.next.back = new_dnode  # 4
                        new_dnode.back = copy        # 5
                        flag = False 
                        break
                else :
                    copy = copy.next
            
            if flag :
                print ("Not Found! ") 
                return
    
    def ins_before (self, data, befored):
        if  self.head is None : 
            print ("List is empty! ")               # Error 0 element
            return
        
        else :
            copy = self.head
            flag = True
            while copy :
                if copy.data == data :
                    if copy.back is None :
                        self.ins_first (befored)     # Error 1 element or only one Node 
                        break 
                    
                    else :
                        new_dnode = dNode (befored)   # 1
                        new_dnode.next = copy         # 2 
                        copy.back.next = new_dnode    # 3
                        new_dnode.back = copy.back    # 4
                        copy.back = new_dnode         # 5
                        flag = False
                        break
                copy = copy.next 
            
            if flag :
                print ("Not Found! ") 
                return
    
     # Del methods

    def del_first (self):
        if self.head is None :
            print ("List is empty! ")               # Error 0 element
            return 
        
        elif self.head.next is None :               # Only one element
            del self.head 
            self.head = None
            return
        
        else :
            copy = self.head 
            self.head = copy.next
            del copy
            return 
    
    def del_last (self):
        if self.head is None :
            print ("List is empty! ")               # Error 0 element
            return
        
        else :
            copy = self.head  
            while copy.next :
                copy = copy.next
            
            if copy.back is None :                # Only one element
                del copy 
                self.head = None
                return

            else :
                copy.back.next = None            
                del copy
                return
    
    def del_before (self, data):
        if self.head is None :
            print ("List is empty!")                # Error 0 element
            return 
        
        elif self.head.data == data :
            print ("This data has no before element! ")     # Error One dnode or first dnode
            return 
        
        else :
            copy = self.head 
            flag = True
            while copy :
                if copy.data == data :
                    acopy = copy.back        # 1
                    copy.back = acopy.back   # 2
                    if acopy.back :
                        acopy.back.next = copy    # 3
                    del acopy                 # 4
                    flag = False
                    return 
                copy = copy.next
            
            if flag :
                print ("Not Found! ") 
                return
    
    def del_after (self, data):
        if self.head is None :
            print ("List is empty!")     # Error 0 element
            return
        
        else :
            copy = self.head 
            flag = True
            while copy :
                if copy.data == data :
                    if copy.next is None :
                        print ("This data has no after element! ")     # Error One dnode or last dnode
                        return
                    
                    else :
                        acopy = copy.next        # 1
                        copy.next = acopy.next   # 2
                        
                        if acopy.next :
                            acopy.next.back = copy    # 3

                        del acopy                 # 4
                        flag = False
                        break
                copy = copy.next
            
            if flag :
                print ("Not Found! ") 
                return
    
    def del_x (self, data):
        if self.head is None :
            print ("List is already empty! ")
            return
        
        elif self.head.data == data :       # Error One dnode or first dnode
            self.del_first () 
            return
        
        copy = self.head 
        flag = True
        while copy :
            if copy.data == data :
                if copy.next is None :        # Error last Dnode 
                    self.del_last ()
                    return
                
                else :
                    copy.back.next = copy.next    # 1
                    copy.next.back = copy.back    # 2
                    del copy
                    flag = False
                    break
            copy = copy.next
        
        if flag :
            print ("Not Found! ") 
            return
        
    def del_all (self):
        if self.head is None :
            print ("List is already empty! ")
            return 
        
        while self.head :
            self.del_first ()
        
    def show (self):
        if self.head is None :
            print ("List is empty! ")
            return

        copy = self.head 
        while copy :
            print (copy.data, end = " ")
            copy = copy.next
