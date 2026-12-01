'''
Problem Statement:
Given a string and a number K, change every kth character to uppercase from beginning in string.

Input Description:
The input consists of a string and an integer K.

Output Description:
The output is the modified string where every Kth character is converted to uppercase.

Sample Input:
string 2

Sample Output:
sTrInG
'''
string_num = input().split()

string = string_num[0]
num = int(string_num[1])

result_string = []

if num == 0:
    print(string)
else:
    count = 0

    for s in string:
        count += 1

        if count % num == 0:
            result_string.append(s.upper())
        else:
            result_string.append(s)

    print("".join(result_string))