'''
Problem Statement:
Given a sequence of strings remove extra spaces in the string(there can be atmost one space between 2 strings).

Input Description:
Input Size : 1<= N <= 100000

Sample Input:
aa abba abba

Sample Output:
aa abba abba
'''
s = input()
string = " ".join(s.split())
print(string)