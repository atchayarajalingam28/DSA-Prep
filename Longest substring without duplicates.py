#Sliding window technique

s="abcabcbb"

left=0
occurence_update={}
max_len=0

for index,ch in enumerate(s):
    if ch in occurence_update and occurence_update[ch]>=left:
        left=occurence_update[ch]+1
    occurence_update[ch]=index
    max_len=max(max_len,index-left+1)

print(max_len)


#occurence_update[ch]>=left: - to avoid movind the left backwards - eg: "abba"
