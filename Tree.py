# Tree درخت

class Tree_node :
    def __init__ (self, data):
        self.data = data
        self.lchild = None   # Left child
        self.rchild = None   # Right child


#  تابع بازگشتی بنویسید تعداد برگ های یک درخت باینری رو بشمارد؟ 


def Count_Leaves (root):
    if root is None :
        return 0
    
    if root.lchild is None and root.rchild is None :
        return 1
    
    return Count_Leaves (root.lchild) + Count_Leaves (root.rchild)


# تابع بازگشتی بنویسید که گره های درجه یک، درخت باینری رو محاسبه کند؟ 


def Count_OneDegree (root):
    if root is None :
        return 0
    
    if root.lchild is None and root.rchild is not None :
        return 1
    
    if root.rchild is None and root.lchild is not None :
        return 1
    
    return Count_OneDegree (root.lchild) + Count_OneDegree (root.rchild)


# تابع بازگشتی بنویسید که گره های درجه دو، درخت باینری رو محاسبه کند؟ 


def Count_TwoDegree (root):
    if root is None :
        return 0 
    
    if root.lchild is None and root.rchild is not None :     # Only Right child
        return  Count_TwoDegree (root.rchild)
    
    if root.rchild is None and root.lchild is not None :
        return  Count_TwoDegree (root.lchild)                # Only Left child 
    
    return Count_TwoDegree (root.rchild) + Count_TwoDegree (root.lchild) + 1 


# تابع بازگشتی بنویسید که حاصل جمع تمامی داده های یک درخت دودویی یا همان باینری را بازگرداند؟ 


def Sum_Tree (root):
    if root is None :
        return 0 
    
    if root.lchild is None and root.rchild is not None :     # Only Right child
        return  Sum_Tree (root.rchild) + root.data 
    
    if root.rchild is None and root.lchild is not None :     # Only Left child 
        return  Sum_Tree (root.lchild)  + root.data 

    return Sum_Tree (root.lchild) + Sum_Tree (root.rchild) + root.data 


# تابع بازگشتی بنویسید که تعداد نود های یک درخت باینری رو بازگرداند؟ 


def Count (root):
    if root is None:
        return 0

    return 1 + Count (root.lchild) + Count (root.rchild) 


# pre-order 
def Pre (root):
    if root is None :
        return 
    
    print (root.data)
    Pre (root.lchild)
    Pre (root.rchild)

# post-order 
def Post (root):
    if root is None :
        return 
    
    Post (root.lchild)
    Post (root.rchild)
    print (root.data)

# In-order 
def Ino (root):
    if root is None :
        return
     
    Ino (root.lchild)
    print (root.data)
    Ino (root.rchild)


#  تابع بازگشتی بنویسید که مقدار  target  رو در یک درخت جستجو کند؟


def Search (root, target):
    if root is None :
        return False 
    
    if root.data == target :
        return True 
    
    return Search (root.lchild) or Search (root.rchild) 


#  تابع بازگشتی بنویسید که مقدار حداکثر یک درخت را بازگرداند؟


def Max_t (root):
    if root is None :
        return float ('-inf')      # float ('-inf')   == منفی بینهایت   ,,,  float ('inf') == مثبت بینهایت 
    
    return max (Max_t (root.lchild), Max_t (root.rchild), root.data)


#  تابع بازگشتی بنویسید که مقدار حداقل یک درخت را بازگرداند؟


def Min_t (root):
    if root is None :
        return float ('inf')
    
    return min (Min_t (root.lchilde), Min_t (root.rchild), root.data)