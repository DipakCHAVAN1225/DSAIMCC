def Binary_search(arr,key):
    low=0
    high=len(arr)-1
    mid=0

    while low<=high:
        if arr[mid] < key:
            low = mid + 1
        elif arr[mid] > key:
            high = mid - 1
        else:
            return mid
    return -1

arr=[10,14,16,23,4,3544,23,35,234,454,12,2,5,4,434,32,1332,432,1,2]
srt=arr.sort()
print(srt)