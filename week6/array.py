#list
lists= [
    ["Ali", "Ahmed", "Awais"], 
    ["Dev", "python", "Web"]
] 

def array_list(lists):
    for row in lists:
        for string in row:
            print(string)
array_list(lists)





#Sum of rows
lists = [
    [11, 13, 67],
    [12, 12, 90],
    [91, 32]
]    
def sum_of_rows(lists):
    result = [sum(row) for row in lists]
    return result
print(sum_of_rows(lists))





#Sum of coloumns
lists = [
    [11, 33],
    [12, 12, 90],
    [91, 43, 32]
]
def sum_of_columns(lists):
    result = []
    for i in range(max(len(row) for row in lists)):
        total = 0

        for row in lists:
            if i < len(row):
                total += row[i]

        result.append(total)
    return result
print(sum_of_columns(lists))




#Diagonal 
lists = [
    [23, 67, 90],
    [45, 89, 32],
    [33, 12, 76]
]
def diagonal(lists):
    length = len(lists[0])

    for row in lists:
        if len(row) != length:
            return False

    result = [row[i] for i, row in enumerate(lists)]

    return result

print(diagonal(lists))