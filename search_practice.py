def linear_search(a, target):
    for i in range(len(a)):
        if a[i]==target:
            return i
    return -1


a = [4, 9, 2, 7, 5]
print(linear_search(a, 7))    # should print 3
print(linear_search(a, 10))   # should print -1


def second_largest(a):
    b = a[0]
   
    for i in range(len(a)):
        if a[i] > b:
            b = a[i]

    s= None 

    for i in range(len(a)):
        if a[i]!=b:
            if s is None or a[i]>s:
                s = a[i]
            
    return s


print(second_largest([4, 9, 2, 7, 5]))   # should print 7
print(second_largest([9, 9, 7]))         # should print 7
print(second_largest([5, 5, 5]))         # should print None



def has_duplicate(a):
    for i in range(len(a)):
        for j in range(i+1, len(a)):
            if a[i]==a[j]:
                return True
            
    return False


print(has_duplicate([4, 9, 2, 7, 5]))   # should print False
print(has_duplicate([4, 9, 2, 9, 5]))   # should print True