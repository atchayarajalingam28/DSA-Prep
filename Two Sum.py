arr=[2,7,11,25]
target=9

hashmap={}

for i in range(0,len(arr)):
    hashmap[arr[i]]=i

for i in range(0,len(arr)):
    x=target-arr[i]
    if x in hashmap and hashmap[x]!=i:
        print(i,hashmap[x])

#Time Complexity: O(n)