def secondLargest(arr):
    arr.sort()
    n=len(arr)
    largest=arr[-1]
    for i in range(n-1,0,-1): 
        if(arr[i]!=largest):
            second=arr[i]
            break
        else:
            second=-1

    return second


arr=[12,23,24,10,11,7,25]
print(secondLargest(arr))