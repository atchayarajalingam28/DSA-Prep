#right rotation of array

arr=[1,2,3,4,5,6,7]
k=3

arr[:]=reversed(arr[:])
arr[:k]=reversed(arr[:k])
arr[k:]=reversed(arr[k:])

print(arr)

#left rotation of array

arr=[1,2,3,4,5,6,7]
k=3

n= len(arr)

arr[:]=reversed(arr[:])
arr[:n-k]=reversed(arr[:n-k])
arr[n-k:]=reversed(arr[n-k:])

print(arr)