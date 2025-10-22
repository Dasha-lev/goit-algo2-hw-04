class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.value = None
        self.subtree_words = 0

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, word, value):
        if not isinstance(word, str):
            raise TypeError("Слово має бути рядком")
        
        node = self.root
        node.subtree_words += 1
        
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            node.subtree_words += 1
            
        node.is_end_of_word = True
        node.value = value

    def _get_node(self, text):
        if not isinstance(text, str):
            raise TypeError("Вхід має бути рядком")
            
        node = self.root
        for char in text:
            if char in node.children:
                node = node.children[char]
            else:
                return None
        return node

class Homework(Trie):
    def __init__(self):
        super().__init__()
        self.reversed_trie = Trie()

    def put(self, word, value):
        super().put(word, value)
        
        reversed_word = word[::-1]
        self.reversed_trie.put(reversed_word, value)

    def count_words_with_suffix(self, pattern) -> int:
        if not isinstance(pattern, str):
            raise TypeError("Суфікс має бути рядком")

        reversed_pattern = pattern[::-1]
        
        start_node = self.reversed_trie._get_node(reversed_pattern)
        
        if start_node is None:
            return 0
            
        return start_node.subtree_words

    def has_prefix(self, prefix) -> bool:
        if not isinstance(prefix, str):
            raise TypeError("Префікс має бути рядком")
            
        node = self._get_node(prefix)
        
        if node is None:
            return False
            
        return node.subtree_words > 0

if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    print("--- Перевірка функціоналу ---")
    
    print("Перевірка суфіксів:")
    assert trie.count_words_with_suffix("e") == 1
    print(f'Суфікс "e": {trie.count_words_with_suffix("e")} (Очікувано 1)')
    
    assert trie.count_words_with_suffix("ion") == 1
    print(f'Суфікс "ion": {trie.count_words_with_suffix("ion")} (Очікувано 1)')
    
    assert trie.count_words_with_suffix("a") == 1
    print(f'Суфікс "a": {trie.count_words_with_suffix("a")} (Очікувано 1)')
    
    assert trie.count_words_with_suffix("at") == 1
    print(f'Суфікс "at": {trie.count_words_with_suffix("at")} (Очікувано 1)')
    
    assert trie.count_words_with_suffix("nana") == 1
    print(f'Суфікс "nana": {trie.count_words_with_suffix("nana")} (Очікувано 1)')

    print("\nПеревірка префіксів:")
    assert trie.has_prefix("app") == True
    print(f'Префікс "app": {trie.has_prefix("app")} (Очікувано True)')
    
    assert trie.has_prefix("bat") == False
    print(f'Префікс "bat": {trie.has_prefix("bat")} (Очікувано False)')
    
    assert trie.has_prefix("ban") == True
    print(f'Префікс "ban": {trie.has_prefix("ban")} (Очікувано True)')
    
    assert trie.has_prefix("ca") == True
    print(f'Префікс "ca": {trie.has_prefix("ca")} (Очікувано True)')
    
    assert trie.has_prefix("catt") == False
    print(f'Префікс "catt": {trie.has_prefix("catt")} (Очікувано False)')

    print("\nУсі тести пройдено!")
