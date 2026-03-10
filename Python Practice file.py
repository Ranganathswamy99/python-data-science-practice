# =====================================================
# PYTHON COMPLETE PRACTICE
# Author: Ranganath
# =====================================================


# =====================================================
# 1. ARITHMETIC OPERATIONS
# =====================================================

print(2 + 3)
print(6 - 3)
print(5 + 3 - 4)

print(9 + 2 * 3)
print((9 + 2) * 3)

print(8 * 8 * 8)

print(8 ** 10)
print(8 ** 3)

print(8 / 3)
print(9 / 2)

print(9 // 2)

print(9 % 2)

num1 = 8 ** 3
print(num1)

print(5 + num1)


# =====================================================
# 2. STRING PRACTICE
# =====================================================

print("ranganath")

print("ranganath" "swamy")

print("ranganath" + " swamy")

print("ranganath's bike")

print('ranganath\'s "bike"')

print("ranganath" * 10)

print(" ranganath " * 5)

print("c:\\users\\ranganath")


# =====================================================
# 3. VARIABLES
# =====================================================

name = "ranganath"
print(name)

name = "swamy"
print(name)

print(name + "swamy ")

name = "ranganath"

print(name + "swamy")
print(name + " swamy")


# =====================================================
# 4. STRING INDEXING
# =====================================================

text = "swamy"

print(text)

print(text[0])
print(text[2])
print(text[3])

print(text[-1])
print(text[-2])


# =====================================================
# 5. STRING SLICING
# =====================================================

print(text[1:4])
print(text[0:5])
print(text[0:3])
print(text[2:100])


# =====================================================
# 6. ESCAPE CHARACTERS
# =====================================================

text = "my name is,\n ranganath"

print(text)


# =====================================================
# 7. MULTILINE STRING
# =====================================================

text = """
my name is
ranganath
"""

print(text)


# =====================================================
# 8. LIST PRACTICE
# =====================================================

nums = [45, 21, 24, 99]

print(nums)

print(nums[0])

print(nums[-1])

print(nums[1:3])


names = ['ranganath', 'harsh', 'kiran']
print(names)


mixed_list = ['ranganath', 67, 66, 6]
print(mixed_list)


mix = [[45, 22, 66, 99], ['ranganath', 'harish', 'kiran']]

print(mix)

print(mix[0])
print(mix[1])

print(len(mix))

print(mix[0][0])
print(mix[1][2])


mix = nums + names
print(mix)


nums.append(33)
print(nums)

print(nums.count(33))

nums.insert(1, 22)
print(nums)

nums.remove(33)
print(nums)

nums.pop(3)
print(nums)

del nums[1:2]
print(nums)

nums.extend([44, 11, 67, 77, 56])
print(nums)

nums.sort()
print(nums)

print(min(nums))
print(max(nums))
print(sum(nums))


# =====================================================
# 9. TUPLE PRACTICE
# =====================================================

tup = 23, 45, 67, 43

print(type(tup))

print(min(tup))
print(max(tup))

print(tup[2])

print(len(tup))


tupA = (2, "ranganath", 7.9)

print(tupA)

num, name, num1 = tupA

print(num)
print(name)
print(num1)


tupB = (34, "ranganath", [3, 4, 5, 6])

print(tupB)

tupB[2][2] = 9

print(tupB)

print(34 in tupB)
print("ranganath" in tupB)
print("reddy" in tupB)


tup_single = (45,)
print(type(tup_single))


# =====================================================
# 10. SET PRACTICE
# =====================================================

set1 = {23, 56, 78, 21, 56}

print(set1)

print(21 in set1)

print(len(set1))

print(type(set1))


# =====================================================
# 11. DICTIONARY PRACTICE
# =====================================================

data = {0: 34, 1: 35, 2: 67, 3: 8}

print(data[2])


data = {0: 'sita', 1: 'ram', 2: 'suresh', 3: 'ranganath'}

print(data[1])


print(data.get('harash', 'not found'))

print(data.get('ranganath', 'not found'))

print(data.get('ram', 'not found'))

print(data.get(1, 'not found'))


data = {
    'ram': 99,
    'raju': 22,
    'ramesh': 66,
    'navin': 66
}

print(data)


keys = {'navin', 'hitesh', 'ranganth'}
values = [34, 33, 44]

dict1 = dict(zip(keys, values))

print(dict1)


data.pop('navin')
print(data)

del data['raju']
print(data)


data = {
    'js': 'vscode',
    'python': ['vscode', 'pycharm'],
    'java': {
        'core': 'vscode',
        'spring': 'intellij'
    }
}

print(data['js'])
print(data['python'])


data1 = {
    'ram': ['java', 'python', 'AI'],
    'navin': {
        'frontend': 'react',
        'backend': 'spring'
    },
    'ranganth': ['python', 'ML', 'AI', 'Power BI']
}

print(data1['ranganth'])
data1