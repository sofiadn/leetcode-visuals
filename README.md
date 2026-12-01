# LeetCode patterns, visualised

Live site: https://sofiadn.github.io/leetcode-visuals/

- **Step-by-step visuals**: 24 animations, one or more per theme (Arrays & Hashing, Two Pointers, Sliding Window, Stack, Binary Search, Linked List, Trees, Graphs, Heap, Prefix Sum, Intervals & Greedy, Backtracking, DP). Each walks through one representative problem with Back / Play / Next (or arrow keys), a plain-English explanation of every step, and the Python solution. Each page checks its own final answer in code.
- **Flashcards** (`cards.html`): 28 pattern cards and 106 problem cards. Swipe or use the arrow keys to move, and tap or press space to flip. Problem cards show an interview-style approach (one or two sentences), the pattern, complexity, notes, and a sample solution that opens with "Show code" or the C key.

Plain HTML/CSS/JS, no build step. Shared look in `style.css` and `site.js`, and the step player in `stepper.js`.

Problem-card approaches live in `tools/approaches.txt` and code in `tools/solutions.py` (tested by `tools/test_solutions.py`). After editing it, run `python3 tools/build_card_code.py` to regenerate `cards-code.js`.
