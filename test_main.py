import unittest

from main import find_duplicates, remove_duplicates


class FindDuplicatesTests(unittest.TestCase):
    def test_finds_nonconsecutive_duplicates_without_changing_input(self):
        numbers = [3, 1, 3, 0, -1, 1, 3]
        self.assertEqual(find_duplicates(numbers), {3, 1})
        self.assertEqual(numbers, [3, 1, 3, 0, -1, 1, 3])

    def test_empty_list(self):
        self.assertEqual(find_duplicates([]), set())

    def test_single_item(self):
        self.assertEqual(find_duplicates([7]), set())

    def test_no_duplicates(self):
        self.assertEqual(find_duplicates([2, 0, -1]), set())

    def test_consecutive_duplicates_including_zero_and_negatives(self):
        self.assertEqual(find_duplicates([0, 0, -3, -3, 2]), {0, -3})

    def test_all_identical(self):
        self.assertEqual(find_duplicates([5, 5, 5]), {5})


class RemoveDuplicatesTests(unittest.TestCase):
    def test_preserves_order_and_input(self):
        numbers = [3, 1, 3, 0, -1, 1, 3]
        self.assertEqual(remove_duplicates(numbers), [3, 1, 0, -1])
        self.assertEqual(numbers, [3, 1, 3, 0, -1, 1, 3])

    def test_empty_list(self):
        self.assertEqual(remove_duplicates([]), [])

    def test_single_item(self):
        self.assertEqual(remove_duplicates([7]), [7])

    def test_consecutive_duplicates(self):
        numbers = [0, 0, -3, -3, -3, 2, 2]
        self.assertEqual(remove_duplicates(numbers), [0, -3, 2])

    def test_all_identical(self):
        self.assertEqual(remove_duplicates([5, 5, 5]), [5])

    def test_returns_new_list_when_no_duplicates(self):
        numbers = [2, 0, -1]
        result = remove_duplicates(numbers)
        self.assertEqual(result, [2, 0, -1])
        self.assertIsNot(result, numbers)
