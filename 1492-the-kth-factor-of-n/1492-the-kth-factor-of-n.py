class Solution(object):
    def kthFactor(self, n, k):

        list_1 = []
        for i in range(1,n+1):
            if n%i == 0:
                list_1 +=[i]
        if k <= len(list_1):
            return list_1[k - 1]
        return -1

       
        
        