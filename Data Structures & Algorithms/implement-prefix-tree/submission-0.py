class PrefixTree:

    def __init__(self):
        self.is_children = {}
        self.is_end = False
        

    def insert(self, word: str) -> None:
        node = self
        for elem in word:
            if elem not in node.is_children:
                node.is_children[elem] = PrefixTree()
            node = node.is_children[elem]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self
        for elem in word:
            if elem in node.is_children:
                node = node.is_children[elem]
            else:
                return False
        return node.is_end

    def startsWith(self, prefix: str) -> bool:
        node = self
        for elem in prefix:
            if elem in node.is_children:
                node = node.is_children[elem]
            else:
                return False
        return True

        
        