def bubble_sort_backwards(list_to_sort):
    sorted = False
    while not sorted:
        swaps = 0
        for i in reversed(range(1, len(list_to_sort))):
            if list_to_sort[i-1] > list_to_sort [i]:
                temp = list_to_sort[i]
                list_to_sort[i] = list_to_sort[i-1]
                list_to_sort[i-1] = temp
                swaps += 1   
        if swaps == 0:
            sorted = True


my_list = [9,8,7,6,5,4,3,2,1]
print("List before sorting: ", my_list)
bubble_sort_backwards(my_list)
print("List after sorting: ", my_list)
