def secondLargest(arr):
  n=len(arr)
  first=second=-1
  for i in range(n):
    if(arr[i]>first):
      first=arr[i]

  for i in range(n):
    if(arr[i]>second and arr[i]!=first):
      second=arr[i]

  return second

arr=[12,23,24,10,11,7,25]
print(secondLargest(arr))
  
