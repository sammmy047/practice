from typing import List
def merge_sort(items: List[T])-> List[T]:
    if len(items)<= 1:
        return list(items)
    mid = len(items)//2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    merged: List[T] = []
    i=j=0
    while i<len(left) and j< len(right):
        if left[i]<= right[j]:
            merged.append(left[i])
            i+=1
        else :
            merged.append(right[j])
            j+=1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def sort_words(words: List[str]) -> List[str]:
    return merge_sort(words)

def sort_numbers(numbers: List[int]) -> List[int]:
    return merge_sort(numbers)

def sort_decimals(numbers: List[float]) -> List[float]:
    return merge_sort(numbers)



# do not modify below this line
print(sort_words(["cherry", "apple", "blueberry", "banana", "watermelon", "zucchini", "kiwi", "pear"]))

print(sort_numbers([1, 5, 3, 2, 4, 11, 19, 9, 2, 5, 6, 7, 4, 2, 6]))

print(sort_decimals([3.14, 2.82, 6.433, 7.9, 21.555, 21.554]))
