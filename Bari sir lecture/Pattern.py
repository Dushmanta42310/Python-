"""PATTERN 1
for i in range(1,6):
    for j in range(1,6):
        print('*',end='')
    print()
"""


"""Methord 1 OF PATTERN 2

for i in range(1,6):
    for j in range(1,6):
        if i>=j:
            print('*',end='')
    print()
"""
"""Methord 2

for i in range(1,6):
    for j in range(1,i+1):
        print('*',end='')
    print()   
"""
""" Methord 3

for i in range(1,6):
    print('* ' * i)
"""


"""PATTERN 3 Methord 1

for i in range (1,6):
    for j in range(1,6-(i-1)):
        print('* ', end='')
    print()
"""


"""PATTERN 3 Methord 1

for i in range(1,6):
    print('* ' * (6-i))
"""

'''
for i in range(1, 6):
    print('  ' * (5-i) + '* ' * i)
'''

'''
for i in range (1,6):
    print(' ' * (i-1) ,end = '')
    print('* ' * (5-(i-1)))
'''

for i in range(1, 6):
    print('  ' * (5-i), end='')
    print('* ' * i)