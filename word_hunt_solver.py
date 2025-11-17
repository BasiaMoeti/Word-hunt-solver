class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_word = True

    def starts_with(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return True

    def is_word(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_word

# Load words from file
trie = Trie()
with open("words_list.txt") as f:
    for line in f:
        word = line.strip().lower()
        if len(word) > 2 and word.isalpha():
            trie.insert(word)

def dfs(board, x, y, visited, path, results, trie):
    if (x, y) in visited:
        return
    path += board[x][y]
    if not trie.starts_with(path):
        return
    if trie.is_word(path):
        results.add(path)
    visited.add((x, y))
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(board) and 0 <= ny < len(board[0]):
                dfs(board, nx, ny, visited.copy(), path, results, trie)

import tkinter as tk

def run_solver():
    grid = [[entry.get().lower() for entry in row] for row in entries]
    results = set()
    for i in range(4):
        for j in range(4):
            dfs(grid, i, j, set(), "", results, trie)
    output.delete(1.0, tk.END)
    for word in sorted(results, key=len, reverse=True):
        output.insert(tk.END, word + "\n")

root = tk.Tk()
root.title("WordHunt Solver")

entries = []

def move_focus(event, i, j):
    if event.char.isalpha():  # Only move on letter input
        next_j = (j + 1) % 4
        next_i = i + (j + 1) // 4
        if next_i < 4:
            entries[next_i][next_j].focus_set()

for i in range(4):
    row = []
    for j in range(4):
        e = tk.Entry(root, width=2, font=('Arial', 24), justify='center')
        e.grid(row=i, column=j, padx=5, pady=5)
        e.bind("<Key>", lambda event, i=i, j=j: move_focus(event, i, j))
        row.append(e)
    entries.append(row)



tk.Button(root, text="Solve", command=run_solver).grid(row=4, column=0, columnspan=4, pady=10)
output = tk.Text(root, height=15, width=20)
output.grid(row=5, column=0, columnspan=4)

root.mainloop()



