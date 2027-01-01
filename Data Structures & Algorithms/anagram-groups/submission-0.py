class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        folders = {}
        for word in strs:
            label = "".join(sorted(word))
            if label in folders:
                folders[label].append(word)
            else:
                folders[label] = [word]
        return list(folders.values())

