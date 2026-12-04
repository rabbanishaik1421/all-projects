'''
Problem Statement:
Given two numbers S1 and S2 represented as strings, return multiplication of the numbers as a string.
NOTE: The numbers can be arbitrarily large and are nonnegative.

Sample Input:
2 10

Sample Output:
20
'''
s1, s2 = map(input().split())
result = int(s1) * int(s2)
print(str(result))