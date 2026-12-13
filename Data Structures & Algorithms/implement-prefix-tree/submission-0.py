class PrefixTreeNode: 
    def __init__(self):
        self.childern = dict()
        self.endOfWord = False



class PrefixTree:

    def __init__(self):
        self.root = PrefixTreeNode()

    def insert(self, word: str) -> None:
        curr = self.root 

        for char in word: 
            if char not in curr.childern: 
                curr.childern[char] = PrefixTreeNode()
            curr = curr.childern[char]
        curr.endOfWord = True

    def search(self, word: str) -> bool:
        curr = self.root
        for char in word: 
            if char not in curr.childern:
                return False 
            curr = curr.childern[char]
        
        return curr.endOfWord 
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for char in prefix: 
            if char not in curr.childern:
                return False 
            curr = curr.childern[char]
        
        return True
        
        