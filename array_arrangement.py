''' Given an array of integers, rearrange the elements such that all duplicate 
elements are placed adjacent to each other while maintining the order of occurence
of each element '''

def rearrange_array(arr):
    count_dict = {}

    for num in arr:
        if num in count_dict:
            count_dict[num] += 1
        else:
            count_dict[num] = 1

    rearranged_arr = []

    for num in arr:
        if num in count_dict:
            rearranged_arr.extend([num]*count_dict[num])
            del count_dict[num]

    return rearranged_arr

# Example usage
arr = [1,2,3,2,4,1,5]
print(rearrange_array(arr))