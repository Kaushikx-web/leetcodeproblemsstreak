class Solution(object):
    def lengthOfLastWord(self, s):
        count = 0
        s = s[::-1].strip()
        for i in s:
            if i != " ":
                count += 1 
            else:
                break
        return(count)

# this is completely based on the string functions

        
