import string
import unittest

from block_markdown import BlockType, block_to_block_type, markdown_to_blocks


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        markdown = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(markdown)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_single_newlines(self):
        markdown = """
This is **bolded** paragraph
This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line
- This is a list
- with items
"""
        blocks = markdown_to_blocks(markdown)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph\nThis is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line\n- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_many_newlines(self):
        markdown = """
This is **bolded** paragraph




This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(markdown)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_no_newlines(self):
        markdown = """This is **bolded** paragraph"""
        blocks = markdown_to_blocks(markdown)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
            ],
        )

    def test_markdown_to_blocks_only_newlines(self):
        markdown = """





        """
        blocks = markdown_to_blocks(markdown)
        self.assertEqual(
            blocks,
            [],
        )

    def test_markdown_to_blocks_empty_string(self):
        markdown = """"""
        blocks = markdown_to_blocks(markdown)
        self.assertEqual(
            blocks,
            [],
        )


class TestBlockToBlockType(unittest.TestCase):
    def test_block_to_blocktype_heading(self):
        markdown_block = "# test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.HEADING, new_block)

    def test_block_to_blocktype_heading_2(self):
        markdown_block = "## test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.HEADING, new_block)

    def test_block_to_blocktype_heading_3(self):
        markdown_block = "### test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.HEADING, new_block)

    def test_block_to_blocktype_heading_4(self):
        markdown_block = "#### test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.HEADING, new_block)

    def test_block_to_blocktype_heading_5(self):
        markdown_block = "##### test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.HEADING, new_block)

    def test_block_to_blocktype_heading_6(self):
        markdown_block = "###### test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.HEADING, new_block)

    def test_block_to_blocktype_heading_7(self):
        markdown_block = "####### test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_heading_bait_no_space(self):
        markdown_block = "######test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_heading_no_space_middle_bait(self):
        markdown_block = "######test string ### test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_code(self):
        markdown_block = """```
test string
```"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.CODE, new_block)

    def test_block_to_blocktype_code_multi_line(self):
        markdown_block = """```
test string
test string
```"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.CODE, new_block)

    def test_block_to_blocktype_code_bait_no_new_line(self):
        markdown_block = """```test string```"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_code_bait_no_closing(self):
        markdown_block = """```
test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_code_bait_no_starting_new_line(self):
        markdown_block = """```test string
```"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_quote_multi_line(self):
        markdown_block = """>
>test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.QUOTE, new_block)

    def test_block_to_blocktype_quote_one_line(self):
        markdown_block = """> test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.QUOTE, new_block)

    def test_block_to_blocktype_quote_multi_line_space_and_no_space(self):
        markdown_block = """> test string
>teststring"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.QUOTE, new_block)

    def test_block_to_blocktype_quote_multi_line_no_space_and_space(self):
        markdown_block = """>test string
> teststring"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.QUOTE, new_block)

    def test_block_to_blocktype_quote_bait_new_line(self):
        markdown_block = """> test string
teststring"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_quote_bait_starting_line(self):
        markdown_block = """test string
> teststring"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_quote_bait_in_middle(self):
        markdown_block = """> test string
> teststring
teststring
> testtring"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_quote_bait_extra_white_space(self):
        markdown_block = """> test string
> teststring
 > teststring
> testtring"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_unordered_list(self):
        markdown_block = "- test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.UNORDERED_LIST, new_block)

    def test_block_to_blocktype_unordered_list_multi_line(self):
        markdown_block = """- test string
- test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.UNORDERED_LIST, new_block)

    def test_block_to_blocktype_unordered_list_multi_line_3(self):
        markdown_block = """- test string
- test string
- test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.UNORDERED_LIST, new_block)

    def test_block_to_blocktype_unordered_list_bait_no_space(self):
        markdown_block = """-test string
- test string
- test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_unordered_list_bait_no_space_middle(self):
        markdown_block = """- test string
-test string
- test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_unordered_list_bait_wrong_start_middle(self):
        markdown_block = """- test string
test string
- test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_unordered_list_bait_extra_space_middle(self):
        markdown_block = """- test string
 - test string
- test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_ordered_list(self):
        markdown_block = "1. test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.ORDERED_LIST, new_block)

    def test_block_to_blocktype_ordered_list_2(self):
        markdown_block = """1. test string
2. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.ORDERED_LIST, new_block)

    def test_block_to_blocktype_ordered_list_3(self):
        markdown_block = """1. test string
2. test string
3. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.ORDERED_LIST, new_block)

    def test_block_to_blocktype_ordered_list_4(self):
        markdown_block = """1. test string
2. test string
3. test string
4. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.ORDERED_LIST, new_block)

    def test_block_to_blocktype_ordered_list_to_11(self):
        markdown_block = """1. test string
2. test string
3. test string
4. test string
5. test string
6. test string
7. test string
8. test string
9. test string
10. test string
11. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.ORDERED_LIST, new_block)

    def test_block_to_blocktype_ordered_list_bait_extra_white_space(self):
        markdown_block = """1. test string
2. test string
3. test string
 4. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_ordered_list_bait_no_space(self):
        markdown_block = """1.test string
2. test string
3. test string
4. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_ordered_list_bait_wrong_count(self):
        markdown_block = """1. test string
3. test string
5. test string
7. test string
9. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_ordered_list_bait_missing_count_middle(self):
        markdown_block = """1. test string
test string
3. test string
test string
4. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_ordered_list_bait_wrong_start(self):
        markdown_block = """2. test string
3. test string
4. test string
5. test string
6. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_paragraph(self):
        markdown_block = "just some text"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_mixed(self):
        markdown_block = """```
# test string
```"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.CODE, new_block)
