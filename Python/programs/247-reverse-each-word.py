'''
247. Reverse Each Word

Problem Statement:
Given a string S of length N, write a program that would reverse every word in the string.

Input Description:
Input Size : 1 <= N <= 100000

Sample Input:
Hello World

Sample Output:
olleH dlroW
'''
strings = list(map(str, input().split()))
new_strings = []
for s in strings:
    new_strings.append(s[::-1])
    
print(*new_strings)