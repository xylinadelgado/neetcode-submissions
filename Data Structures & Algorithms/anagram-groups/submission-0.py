class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Understand
        # Input: List of strings
        # Output: Lists of lists containing grouped 
        # Conditions:Words in each group must have the same chars and char frequecies
        # Plan
        #1. create an empty dictionary-
        #2. Loop through each word-
        #3. sort each word alphabetically-
        #4. If the key exsists, append the original word
        #5. other wise, create a new group
        #6. Return all the groups as a list


        # Implement
        groups = {}

        for word in strs:
            key = "".join(sorted(word))
            if key in groups:
                groups[key].append(word)
            else:
                groups[key] = [word]
        return list(groups.values())
