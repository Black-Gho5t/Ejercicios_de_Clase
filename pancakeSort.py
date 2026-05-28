numeros = [3,7,1,9,3,8]

# pancake sort

def flip(arr, k):
    i = 0 
    while i < k:
        [arr[i], arr[k]] = [arr[k], arr[i]]
        i += 1 
        k -= 1
        
def pancake(arr):
    for i in range(len(arr)-1, 0, -1):
        maximo = 0
        for j in range(1, i+1):
            if (arr[j] > arr[maximo]):
                maximo = j
        if maximo == i - 1:
            continue
        if maximo > 0:
            flip(arr,maximo)
        flip(arr, i)
    return arr
print(pancake(numeros))
