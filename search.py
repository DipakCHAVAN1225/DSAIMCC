def Search(arr,key):
    for i in range(len(arr)):
        if(arr[i]==key):
            return i
    return -1

arr=[1,23,5,43,65,65,4,3,2,3]
key=12
res=(Search(arr,key))
if res!=-1:
    print("key fount at:",res)
else:
    print("key not found")