class Solution:
    def isPalindrome(self, x: int) -> bool:
        num=x
        rev=0
        while num>0:
            dig=num%10
            rev=rev*10+dig
            num=num//10
        return rev==x

