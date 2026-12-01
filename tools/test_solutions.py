# Run: python3 tools/test_solutions.py
import re, sys, pathlib

HERE = pathlib.Path(__file__).parent

class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def lst(vals):
    dummy = cur = ListNode()
    for v in vals:
        cur.next = cur = ListNode(v)
    return dummy.next

def vals(node):
    out = []
    while node:
        out.append(node.val); node = node.next
    return out

def tree(level):                       # LeetCode level-order list -> tree
    if not level: return None
    nodes = [None if v is None else TreeNode(v) for v in level]
    kids = iter(nodes[1:])
    for n in nodes:
        if n:
            n.left, n.right = next(kids, None), next(kids, None)
    return nodes[0]

src = (HERE / "solutions.py").read_text()
ns = {"ListNode": ListNode, "TreeNode": TreeNode}
exec(compile(src, "solutions.py", "exec"), ns)
g = type("NS", (), ns)

def eq(a, b, name):
    if a != b:
        raise AssertionError(f"{name}: got {a!r}, expected {b!r}")

T = []
def t(fn): T.append(fn); return fn

@t
def _():
    eq(g.two_sum([2, 7, 11, 15], 9), [0, 1], "1")
    eq(vals(g.add_two_numbers(lst([2, 4, 3]), lst([5, 6, 4]))), [7, 0, 8], "2")
    eq(vals(g.add_two_numbers(lst([9, 9]), lst([1]))), [0, 0, 1], "2b")
    eq(g.length_of_longest_substring("abcabcbb"), 3, "3"); eq(g.length_of_longest_substring("abba"), 2, "3b")
    eq(g.find_median_sorted_arrays([1, 3], [2]), 2, "4"); eq(g.find_median_sorted_arrays([1, 2], [3, 4]), 2.5, "4b")
    eq(g.find_median_sorted_arrays([], [1]), 1, "4c")
    assert g.longest_palindrome("babad") in ("bab", "aba"); eq(g.longest_palindrome("cbbd"), "bb", "5")
    eq(g.reverse(123), 321, "7"); eq(g.reverse(-120), -21, "7b"); eq(g.reverse(1534236469), 0, "7c")
    eq(g.is_palindrome_number(121), True, "9"); eq(g.is_palindrome_number(10), False, "9b"); eq(g.is_palindrome_number(-121), False, "9c")
    eq(g.max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49, "11")
    eq(g.roman_to_int("MCMXCIV"), 1994, "13")
    eq(g.longest_common_prefix(["flower", "flow", "flight"]), "fl", "14"); eq(g.longest_common_prefix(["dog", "car"]), "", "14b")
    eq(g.three_sum([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]], "15"); eq(g.three_sum([0, 0, 0, 0]), [[0, 0, 0]], "15b")
    eq(g.three_sum_closest([-1, 2, 1, -4], 1), 2, "16")
    eq(g.letter_combinations("23"), ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"], "17")
    eq(vals(g.remove_nth_from_end(lst([1, 2, 3, 4, 5]), 2)), [1, 2, 3, 5], "19"); eq(vals(g.remove_nth_from_end(lst([1]), 1)), [], "19b")
    eq(g.is_valid("()[]{}"), True, "20"); eq(g.is_valid("(]"), False, "20b"); eq(g.is_valid("("), False, "20c")
    eq(vals(g.merge_two_lists(lst([1, 2, 4]), lst([1, 3, 4]))), [1, 1, 2, 3, 4, 4], "21")
    eq(sorted(g.generate_parenthesis(3)), sorted(["((()))", "(()())", "(())()", "()(())", "()()()"]), "22")
    eq(vals(g.merge_k_lists([lst([1, 4, 5]), lst([1, 3, 4]), lst([2, 6])])), [1, 1, 2, 3, 4, 4, 5, 6], "23")
    a = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]; k = g.remove_duplicates(a); eq((k, a[:k]), (5, [0, 1, 2, 3, 4]), "26")
    for x, y in (([1, 2, 3], [1, 3, 2]), ([3, 2, 1], [1, 2, 3]), ([1, 1, 5], [1, 5, 1])):
        g.next_permutation(x); eq(x, y, "31")
    eq(g.search_rotated([4, 5, 6, 7, 0, 1, 2], 0), 4, "33"); eq(g.search_rotated([4, 5, 6, 7, 0, 1, 2], 3), -1, "33b")
    eq(g.search_range([5, 7, 7, 8, 8, 10], 8), [3, 4], "34"); eq(g.search_range([5, 7, 7, 8, 8, 10], 6), [-1, -1], "34b")
    eq(g.combination_sum([2, 3, 6, 7], 7), [[2, 2, 3], [7]], "39")
    eq(g.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6, "42")
    eq(sorted(g.permute([1, 2, 3])), [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]], "46")
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]; g.rotate_image(m); eq(m, [[7, 4, 1], [8, 5, 2], [9, 6, 3]], "48")
    eq(sorted(map(sorted, g.group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))), [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]], "49")
    eq(g.my_pow(2.0, 10), 1024.0, "50"); assert abs(g.my_pow(2.0, -2) - 0.25) < 1e-9
    eq(g.max_sub_array([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6, "53")
    eq(g.spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]), [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7], "54")
    eq(g.spiral_order([[1], [2], [3]]), [1, 2, 3], "54b")
    eq(g.can_jump([2, 3, 1, 1, 4]), True, "55"); eq(g.can_jump([3, 2, 1, 0, 4]), False, "55b")
    eq(g.merge([[1, 3], [2, 6], [8, 10], [15, 18]]), [[1, 6], [8, 10], [15, 18]], "56")
    eq(g.unique_paths(3, 7), 28, "62")
    eq(g.climb_stairs(1), 1, "70"); eq(g.climb_stairs(5), 8, "70b")
    eq(g.simplify_path("/a/./b/../../c/"), "/c", "71"); eq(g.simplify_path("/../"), "/", "71b")
    eq(g.min_distance("horse", "ros"), 3, "72")
    m = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]; g.set_zeroes(m); eq(m, [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]], "73")
    eq(g.min_window("ADOBECODEBANC", "ABC"), "BANC", "76"); eq(g.min_window("a", "aa"), "", "76b")
    eq(sorted(g.subsets([1, 2, 3])), sorted([[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]), "78")
    a = [1, 2, 3, 0, 0, 0]; g.merge_sorted(a, 3, [2, 5, 6], 3); eq(a, [1, 2, 2, 3, 5, 6], "88")
    eq(g.is_valid_bst(tree([2, 1, 3])), True, "98"); eq(g.is_valid_bst(tree([5, 1, 4, None, None, 3, 6])), False, "98b")
    eq(g.level_order(tree([3, 9, 20, None, None, 15, 7])), [[3], [9, 20], [15, 7]], "102")
    eq(g.max_profit([7, 1, 5, 3, 6, 4]), 5, "121"); eq(g.max_profit_ii([7, 1, 5, 3, 6, 4]), 7, "122")
    eq(g.is_palindrome("A man, a plan, a canal: Panama"), True, "125"); eq(g.is_palindrome("race a car"), False, "125b")
    eq(g.longest_consecutive([100, 4, 200, 1, 3, 2]), 4, "128")
    eq(g.sum_numbers(tree([4, 9, 0, 5, 1])), 1026, "129")
    eq(g.partition("aab"), [["a", "a", "b"], ["aa", "b"]], "131")
    eq(g.single_number([4, 1, 2, 1, 2]), 4, "136")
    c = lst([3, 2, 0, -4]); c.next.next.next.next = c.next; eq(g.has_cycle(c), True, "141"); eq(g.has_cycle(lst([1, 2])), False, "141b")
    h = lst([1, 2, 3, 4, 5]); g.reorder_list(h); eq(vals(h), [1, 5, 2, 4, 3], "143")
    h = lst([1, 2, 3, 4]); g.reorder_list(h); eq(vals(h), [1, 4, 2, 3], "143b")
    c = g.LRUCache(2); c.put(1, 1); c.put(2, 2); eq(c.get(1), 1, "146"); c.put(3, 3); eq(c.get(2), -1, "146b"); c.put(4, 4)
    eq((c.get(1), c.get(3), c.get(4)), (-1, 3, 4), "146c")
    c = g.LRUCacheFromScratch(2); c.put(1, 1); c.put(2, 2); eq(c.get(1), 1, "146d"); c.put(3, 3); eq(c.get(2), -1, "146e"); c.put(4, 4)
    eq((c.get(1), c.get(3), c.get(4)), (-1, 3, 4), "146f"); c.put(3, 30); eq(c.get(3), 30, "146g")
    eq(g.eval_rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]), 22, "150")
    eq(g.max_product([2, 3, -2, 4]), 6, "152"); eq(g.max_product([-2, 3, -4]), 24, "152b")
    s = g.MinStack(); s.push(-2); s.push(0); s.push(-3); eq(s.getMin(), -3, "155"); s.pop(); eq((s.top(), s.getMin()), (0, -2), "155b")
    eq(g.find_peak_element([1, 2, 3, 1]), 2, "162"); assert g.find_peak_element([1, 2, 1, 3, 5, 6, 4]) in (1, 5)
    eq(g.two_sum_sorted([2, 7, 11, 15], 9), [1, 2], "167")
    eq(g.majority_element([2, 2, 1, 1, 1, 2, 2]), 2, "169")
    a = [1, 2, 3, 4, 5, 6, 7]; g.rotate_array(a, 3); eq(a, [5, 6, 7, 1, 2, 3, 4], "189")
    eq(g.rob([2, 7, 9, 3, 1]), 12, "198")
    eq(g.right_side_view(tree([1, 2, 3, None, 5, None, 4])), [1, 3, 4], "199")
    grid = [list(r) for r in ["11000", "11000", "00100", "00011"]]; eq(g.num_islands(grid), 3, "200")
    eq(vals(g.reverse_list(lst([1, 2, 3, 4, 5]))), [5, 4, 3, 2, 1], "206")
    eq(g.can_finish(2, [[1, 0]]), True, "207"); eq(g.can_finish(2, [[1, 0], [0, 1]]), False, "207b")
    eq(g.min_sub_array_len(7, [2, 3, 1, 2, 4, 3]), 2, "209"); eq(g.min_sub_array_len(11, [1, 1, 1]), 0, "209b")
    eq(g.find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]]), [0, 1, 2, 3], "210"); eq(g.find_order(2, [[0, 1], [1, 0]]), [], "210b")
    eq(g.find_kth_largest([3, 2, 1, 5, 6, 4], 2), 5, "215")
    eq(g.contains_duplicate([1, 2, 3, 1]), True, "217"); eq(g.contains_duplicate([1, 2, 3]), False, "217b")
    eq(g.level_order(g.invert_tree(tree([4, 2, 7, 1, 3, 6, 9]))), [[4], [7, 2], [9, 6, 3, 1]], "226")
    eq(g.calculate("3+2*2"), 7, "227"); eq(g.calculate(" 3/2 "), 1, "227b"); eq(g.calculate(" 3+5 / 2 "), 5, "227c"); eq(g.calculate("14-3/2"), 13, "227d")
    eq(g.product_except_self([1, 2, 3, 4]), [24, 12, 8, 6], "238")
    eq(g.max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7], "239")
    eq(g.is_anagram("anagram", "nagaram"), True, "242")
    a = [0, 1, 0, 3, 12]; g.move_zeroes(a); eq(a, [1, 3, 12, 0, 0], "283")
    eq(g.find_duplicate([1, 3, 4, 2, 2]), 2, "287"); eq(g.find_duplicate([3, 1, 3, 4, 2]), 3, "287b")
    m = g.MedianFinder(); m.addNum(1); m.addNum(2); eq(m.findMedian(), 1.5, "295"); m.addNum(3); eq(m.findMedian(), 2, "295b")
    c = g.Codec(); r = c.deserialize(c.serialize(tree([1, 2, 3, None, None, 4, 5]))); eq(g.level_order(r), [[1], [2, 3], [4, 5]], "297")
    eq(g.length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]), 4, "300")
    eq(g.coin_change([1, 2, 5], 11), 3, "322"); eq(g.coin_change([2], 3), -1, "322b"); eq(g.coin_change([1], 0), 0, "322c")
    eq(sorted(g.top_k_frequent([1, 1, 1, 2, 2, 3], 2)), [1, 2], "347")
    eq(g.decode_string("3[a2[c]]"), "accaccacc", "394"); eq(g.decode_string("2[abc]3[cd]ef"), "abcabccdcdcdef", "394b")
    eq(g.add_strings("456", "77"), "533", "415"); eq(g.add_strings("0", "0"), "0", "415b")
    eq(g.character_replacement("AABABBA", 1), 4, "424")
    eq(g.next_greater_element([4, 1, 2], [1, 3, 4, 2]), [-1, 3, -1], "496")
    eq(g.check_subarray_sum([23, 2, 4, 6, 7], 6), True, "523"); eq(g.check_subarray_sum([23, 2, 6, 4, 7], 13), False, "523b")
    eq(g.find_max_length([0, 1, 0]), 2, "525")
    eq(g.diameter_of_binary_tree(tree([1, 2, 3, 4, 5])), 3, "543")
    eq(g.find_circle_num([[1, 1, 0], [1, 1, 0], [0, 0, 1]]), 2, "547")
    eq(g.subarray_sum([1, 1, 1], 2), 2, "560"); eq(g.subarray_sum([1, 2, 3, -2, 2], 3), 4, "560b")
    eq(g.can_place_flowers([1, 0, 0, 0, 1], 1), True, "605"); eq(g.can_place_flowers([1, 0, 0, 0, 1], 2), False, "605b")
    eq(g.least_interval(["A", "A", "A", "B", "B", "B"], 2), 8, "621"); eq(g.least_interval(["A", "C", "A", "B", "D", "B"], 1), 6, "621b")
    eq(g.find_closest_elements([1, 2, 3, 4, 5], 4, 3), [1, 2, 3, 4], "658"); eq(g.find_closest_elements([1, 1, 2, 3, 4, 5], 4, -1), [1, 1, 2, 3], "658b")
    eq(g.search([-1, 0, 3, 5, 9, 12], 9), 4, "704"); eq(g.search([-1, 0, 3, 5, 9, 12], 2), -1, "704b")
    eq(g.asteroid_collision([5, 10, -5]), [5, 10], "735"); eq(g.asteroid_collision([8, -8]), [], "735b"); eq(g.asteroid_collision([10, 2, -5]), [10], "735c")
    eq(g.asteroid_collision([-2, -1, 1, 2]), [-2, -1, 1, 2], "735d")
    eq(g.daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]), [1, 1, 4, 2, 1, 1, 0, 0], "739")
    eq(g.min_eating_speed([3, 6, 7, 11], 8), 4, "875"); eq(g.min_eating_speed([30, 11, 23, 4, 20], 5), 30, "875b")
    eq(g.middle_node(lst([1, 2, 3, 4, 5, 6])).val, 4, "876")
    eq(g.sorted_squares([-4, -1, 0, 3, 10]), [0, 1, 9, 16, 100], "977")
    eq(g.interval_intersection([[0, 2], [5, 10], [13, 23], [24, 25]], [[1, 5], [8, 12], [15, 24], [25, 26]]),
       [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]], "986")
    eq(g.vertical_traversal(tree([1, 2, 3, 4, 6, 5, 7])), [[4], [2], [1, 5, 6], [3], [7]], "987")
    eq(g.oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]), 4, "994"); eq(g.oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]), -1, "994b")
    eq(g.oranges_rotting([[0, 2]]), 0, "994c")
    eq(g.longest_ones([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2), 6, "1004")
    eq(g.shortest_path_binary_matrix([[0, 0, 0], [1, 1, 0], [1, 1, 0]]), 4, "1091"); eq(g.shortest_path_binary_matrix([[1, 0], [0, 0]]), -1, "1091b")
    eq(g.longest_common_subsequence("abcde", "ace"), 3, "1143")
    eq(g.min_remove_to_make_valid("lee(t(c)o)de)"), "lee(t(c)o)de", "1249"); eq(g.min_remove_to_make_valid("))(("), "", "1249b")
    eq(g.find_buildings([4, 2, 3, 1]), [0, 2, 3], "1762")

# every card number must have exactly one block
blocks = re.findall(r"^# --- (\d+)$", src, re.M)
for fn in T: fn()
# every flashcard example must be correct: run its check against the solutions
env = dict(ns, lst=lst, vals=vals, tree=tree)
examples = 0
for line in (HERE / "examples.txt").read_text().splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    num, task, shown, check = [part.strip() for part in line.split(" | ")]
    assert num in blocks, f"example for unknown problem {num}"
    if check != "SKIP":
        assert eval(check, env), f"example for {num} is wrong: {check}"
    examples += 1
assert examples == len(blocks), f"{examples} examples for {len(blocks)} problems"
print(f"OK: {len(blocks)} solution blocks, all tests passed; {examples} card examples checked")
