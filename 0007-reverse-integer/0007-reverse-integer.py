class Solution:
    def reverse(self, x: int) -> int:
        num=abs(x)
        rev=0
        limit = 2**31 if x<0 else 2**31-1

        while num>0:
            dig = num%10
            if rev >limit//10 or(rev==limit//10 and dig>limit%10):
                return 0
            rev=rev*10+dig
            num=num//10
        if x <0:
            rev = -rev
        if rev< -(2**31) or rev> (2**31)-1:
            return 0
        
        return rev

        
        