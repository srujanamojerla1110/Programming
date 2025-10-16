from utils import time_cal
import time
@time_cal
def linear_search(given_list, find_number):
    for element in given_list:
        if element == find_number:
            return element
    return "number not found"
@time_cal
def binary_search_recurse(given_list, find_number, first_index, last_index):
        if(first_index > last_index):
            return "number not found"
        mid_index = (first_index + last_index)//2
        mid_element = given_list[mid_index]
        
        if last_index >= len(given_list) or first_index < 0:
            return "out of bound"
            
        if mid_element == find_number:
            return mid_index
                
        if mid_element < find_number:
            return binary_search_recurse(given_list, find_number, mid_index +1, last_index) 
        else:
            return binary_search_recurse(given_list, find_number, first_index , mid_index -1)
            
@time_cal
def binary_search(given_list, find_number):
        first_index = 0
        last_index = len(given_list) -1
        
        
        while first_index <= last_index:
            mid_index = (first_index + last_index)//2
            mid_element = given_list[mid_index]
            
            if mid_element == find_number:
                return mid_index
                
            if mid_element < find_number:
                first_index = mid_index + 1
            else:
                last_index = mid_index - 1
        return "number not found"   

if __name__ == "__main__":
    b = [1, 4, 7, 56, 68, 78, 90, 104]
    a = range(1, 100000000)
    print(binary_search(a, 999999))
        
    
    print(binary_search_recurse(a, 999999 , 0 ,len(a)-1)) 
    
    print(linear_search(a, 999999))
            
                
                
        
            
            
