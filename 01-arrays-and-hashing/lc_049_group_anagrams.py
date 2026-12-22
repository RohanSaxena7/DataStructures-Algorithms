"""
Problem: LC 49 - Group Anagrams
Pattern: Hash Map (Canonical Key Grouping)
Trick: Sort each word into a shared string key ("".join(sorted(word))) and group matching words into lists.
Complexity: Time O(n * k log k) | Space O(n * k)
"""

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #create a dict to store pairs
        groups = {}
        #run a loop through the strs
        for word in strs:
            #sorting each word alphabetically and then making it a char
            key = "".join(sorted(word))
            #see if the key is already in the groups dict
            if key in groups:
                #append the word to the values of that key
                groups[key].append(word)
            else:
                #otherwise create a new key with the value as 'word'
                groups[key] = [word]
        #return the entire groups dictionary values as a list
        return list(groups.values())
