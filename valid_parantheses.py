str="[)"

lis=[]

for i in str:
    if i=='(' or i=='{' or i=='[':
        lis.append(i)
    elif len(lis)!=0 and i==')' and lis[-1]=='(':
        lis.pop()
    elif len(lis)!=0 and i=='}' and lis[-1]=='{':
        lis.pop()
    elif len(lis)!=0 and i==']' and lis[-1]=='[':
        lis.pop()
    else:
        print ("false")
if len(lis)==0:
    print("true")
else:
    print("false")