"""
Problem: LC 271 - Encode and Decode Strings
Pattern: String Design (Length-Prefix Serialization + Pointer Jumping)
Trick: Prefix each word with str(len(word)) + "#"; decode by finding "#", reading length, slicing exact chars, and jumping i forward.
Complexity: Time O(n) | Space O(n)
"""
class Solution:

    def encode(self, strs: List[str]) -> str:
        #encoding the string, creating a list to store them
        parts = []
        for word in strs:
            parts.append(str(len(word))+ "#" + word)
        #create a single string out of this list
        encoded_str = "".join(parts)
        return encoded_str

    def decode(self, s: str) -> List[str]:
        #decoding the encoded string
        #2 points i and j to traverse, length to calculate length
        #a list to store the decoded characters
        decoded_list = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            slice_word = s[j+1: j+1+length]
            i = j+1+length
            decoded_list.append(slice_word)
        return decoded_list
        
