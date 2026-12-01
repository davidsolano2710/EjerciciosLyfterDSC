def bubble_sort(list_to_sort):
    
    sorted = False
    while not sorted:
        swaps = 0
        for i in range(len(list_to_sort) - 1):
            if list_to_sort[i] > list_to_sort [i+1]:
                temp = list_to_sort[i]
                list_to_sort[i] = list_to_sort[i+1]
                list_to_sort[i+1] = temp
                swaps += 1       
        if swaps == 0:
            sorted = True
        
    
my_list = [66, 5, 2, 1, 2, 2, 9, 1, 7, 6, 52, 12, 612, 66, 2, 66]
print("List before sorting: ", my_list)
bubble_sort(my_list)
print("List after sorting: ", my_list)