#quickshort

def partition(array,low,high):
    pivot=array[low]
    i=low+1
    j=high
    while True:
        while i<=j and array[i]<=pivot:
            i+=1
        while j>=i and array[j]>=pivot:
            j-=1
        if i<j:
            array[i],array[j]=array[j],array[i]
        else:
            break
    array[low],array[j]=array[j],array[low]
    return j

def quicksort(array,i,j):
    if i<j:
        id=partition(array,i,j)
        quicksort(array,i,id-1)
        quicksort(array,id+1,j)


def printList(arr,n):
    for i in range(n):
        print(arr[i],end=" ")
    print()

arr1=[2,54,32,45,21,42,53,-24,3,-3,232,-34,45,334,564,3,245,2,24,5]
quicksort(arr1,0,len(arr1)-1)
printList(arr1,len(arr1))

