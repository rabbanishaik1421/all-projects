'''
182. First 1's Position in Binary Product

Problem Statement:
Print the position of first 1 from left to right, in binary representation of product of 2 integers after the first one.

Sample Input:
18 2

Sample Output:
4
'''
a, b = map(int, input().split())
product = a * b
binary = bin(product)[2:]
position = binary.find('1', 1)+1
print(position)