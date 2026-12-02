'''
248. Subset Check of Arrays

Problem Statement:
Given 2 numbers N and M followed by 2 arrays A an B of sizes N and M. Check if array B is a subset of array A. if yes print 'yes' else print 'no'.

Input Description:
Input Size : 1 <= N <= 1000000

Sample Input:
7 6
1 2 3 4 5 6 7
3 4 5 6 7 1

Sample Output:
yes
'''
n, m = map(int, input().split())
arr_a = list(map(int, input().split()))
arr_b = list(map(int, input().split()))
if set(arr_b).issubset(arr_a):
    print("yes")
else:
    print("no")