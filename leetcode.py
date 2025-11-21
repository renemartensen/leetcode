from typing import List
from typing import Optional
from collections import deque

#Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:

    def myAtoi(self, s: str) -> int:
        s = "3-5"
        s = s.strip(" ")
        if s.startswith("+") and len(s) > 1 and not s[1].isdigit():
            return 0
        if s.startswith("-") and len(s) > 1 and not s[1].isdigit():
            return 0
        
        s = s.strip("+")
        extracted_number = ""
        number_has_started = False
        for c in s:
            if c == "-" and not number_has_started:
                extracted_number += "-"
                number_has_started = True
            elif c.isdigit():
                extracted_number += c
                number_has_started = True
            else:
                break

        sign = ""
        if extracted_number.startswith("-"):
            sign = "-"
            
        extracted_number= extracted_number.strip("-")

        extracted_number = extracted_number.lstrip("0")
        if extracted_number == "" or extracted_number.startswith("-"):
                extracted_number= "0"

        extracted_number = sign + extracted_number
        
        x = int(extracted_number)
        print(x)

        if x > 2**31-1:
            return 2**31-1
        elif x < -2**31:
            return -2**31
        else:
            return x  


    def reverse(self, x: int) -> int:
        s = str(x)

        sign = ""
        if s.startswith("-"):
            sign = "-"
            s= s.lstrip("-")

        s = sign + s[::-1].lstrip("0")
        if s == "":
            s= "0"
        x = int(s)

        if x > 2**31-1 or x < -2**31:
            return 0
        else:
            return x  


    def longestPalindrome(self, s: str) -> str:
        
        max_length = 0
        max_pal = deque()
        for i in range(len(s)):
            curr_pal = deque()

            # odd pal
            center = s[i]
            curr_pal.append(center)
            l = i-1
            r = i+1
            while r < len(s) and l >= 0 and s[l] == s[r]:
                curr_pal.appendleft(s[l])
                curr_pal.append(s[r])
                l -= 1
                r += 1
            if (len(curr_pal) > max_length):
                max_length = len(curr_pal)
                max_pal = curr_pal

            # even pal
            curr_pal = deque()
            l = i
            r = i + 1 
            while r < len(s) and l >= 0 and s[l] == s[r]:
                curr_pal.appendleft(s[l])
                curr_pal.append(s[r])
                l -= 1
                r += 1
            if (len(curr_pal) > max_length):
                max_length = len(curr_pal)
                max_pal = curr_pal
        
        return "".join(max_pal)

        



    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        merged_array = []
        i,j =0,0
        while True:
            
            if i == len(nums1):
                merged_array.extend(nums2[j:])
                break
            elif j == len(nums2):
                merged_array.extend(nums1[i:])
                break

            curr1 = nums1[i]
            curr2 = nums2[j]
            
            if curr1 <= curr2:
                merged_array.append(curr1)
                i += 1
            else: 
                merged_array.append(curr2)
                j += 1
        
        length = len(merged_array)
        if length % 2 == 0:
            l: float = merged_array[int(length / 2) -1]
            r: float = merged_array[int(length / 2 +1 -1)]
            median = (l + r) / 2.0
        else:
            median = merged_array[int(length / 2+1 -1)]
        return median   

        


    def lengthOfLongestSubstring(self, s: str) -> int:
            curr_substring = set()
            left = 0
            max_length = 0

            for right in range(len(s)):
                curr_right = s[right]
                while curr_right in curr_substring:
                    curr_left = s[left]
                    curr_substring.remove(curr_left)
                    left += 1

                curr_substring.add(curr_right)
                max_length = max(max_length, len(curr_substring))

            return max_length






    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        def reverse_list(l):

            def reverse(l, acc):
                if l is None:
                    return acc        
                acc.append(l.val)
                return reverse(l.next, acc)

            rev_list = reverse(l, [])

            def build_list(reversed_list):
                l = None
                for val in reversed_list:
                    l = ListNode(val, l)
                return l
            
            return build_list(rev_list)



        def add(l1, l2, acc, carry):    
            if l1 and l2:
                val1 , val2 = l1.val, l2.val
                added_val = val1 + val2 + carry
                if added_val > 9: 
                    remainder = added_val - 10
                    acc = ListNode(remainder, next = acc)
                    return add(l1.next, l2.next, acc, 1)
                else: 
                    acc = ListNode(added_val, next=acc)
                    return add(l1.next, l2.next, acc, 0)
            elif l1 and not l2:
                val1 = l1.val
                added_val = val1 + carry
                if added_val > 9: 
                    remainder = added_val - 10
                    acc = ListNode(remainder, next=acc)
                    return add(l1.next, None, acc, 1)
                else: 
                    acc = ListNode(added_val, next=acc)
                    return add(l1.next, None, acc, 0)
            elif not l1 and l2:
                val2 = l2.val
                added_val = val2 + carry
                if added_val > 9: 
                    remainder = added_val - 10
                    acc = ListNode(remainder, next=acc)
                    return add(None, l2.next, acc, 1)
                else: 
                    acc = ListNode(added_val, next=acc)
                    return add(None, l2.next, acc, 0)
            else:
                if carry == 1:
                    return ListNode(1, next=acc)
                else:
                    return acc
            
        res = add(l1, l2, None, 0)
        res_rev = reverse_list(res)
        return res_rev

    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        num_to_index = {}
        for i, num in enumerate(nums): 
            remainder = target - num
            if remainder in num_to_index:
                return [num_to_index[remainder], i]
            
            num_to_index[num] = i

            

if __name__ == '__main__':
    s = "PAYPALISHIRING"
    sol = Solution()
    sol.myAtoi("3434")
        