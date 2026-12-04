class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x< 0: #121>0
            return False
        div=1
        while x >=10*div: #121>10*1 #121>10*10
            div*=10 #div=10 #div=100 
        while x: 
            right=x%10 #right=121%10=1
            left=x//div #left=

            if left!=right:
                return False
            
            x=(x%div)//10
            div//=100
        return True