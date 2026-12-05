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

    def test_block_to_blocktype_heading_bait(self):
        markdown_block = "######test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_heading_bait2(self):
        markdown_block = "######test string ### test string"
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_code(self):
        markdown_block = """```
test string
```"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.CODE, new_block)

    def test_block_to_blocktype_code2(self):
        markdown_block = """```
test string
test string
```"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.CODE, new_block)

    def test_block_to_blocktype_code_bait(self):
        markdown_block = """```test string```"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_code_bait_2(self):
        markdown_block = """```
test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_code_bait_3(self):
        markdown_block = """```test string
```"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_quote(self):
        markdown_block = """>
>test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.QUOTE, new_block)

    def test_block_to_blocktype_quote_2(self):
        markdown_block = """> test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.QUOTE, new_block)

    def test_block_to_blocktype_quote_3(self):
        markdown_block = """> test string
>teststring"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.QUOTE, new_block)

    def test_block_to_blocktype_quote_4(self):
        markdown_block = """>test string
> teststring"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.QUOTE, new_block)

    def test_block_to_blocktype_quote_bait(self):
        markdown_block = """> test string
teststring"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_quote_bait_2(self):
        markdown_block = """test string
> teststring"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_quote_bait_3(self):
        markdown_block = """> test string
> teststring
teststring
> testtring"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_quote_bait_4(self):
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

    def test_block_to_blocktype_unordered_list_2(self):
        markdown_block = """- test string
- test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.UNORDERED_LIST, new_block)

    def test_block_to_blocktype_unordered_list_3(self):
        markdown_block = """- test string
- test string
- test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.UNORDERED_LIST, new_block)

    def test_block_to_blocktype_unordered_list_bait(self):
        markdown_block = """-test string
- test string
- test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_unordered_list_bait_2(self):
        markdown_block = """- test string
-test string
- test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_unordered_list_bait_3(self):
        markdown_block = """- test string
test string
- test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_unordered_list_bait_4(self):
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

    def test_block_to_blocktype_ordered_list_bait(self):
        markdown_block = """1. test string
2. test string
3. test string
 4. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_ordered_list_bait_2(self):
        markdown_block = """1.test string
2. test string
3. test string
4. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_ordered_list_bait_3(self):
        markdown_block = """1. test string
3. test string
5. test string
7. test string
9. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_ordered_list_bait_4(self):
        markdown_block = """1. test string
test string
3. test string
test string
4. test string"""
        new_block = block_to_block_type(markdown_block)
        self.assertEqual(BlockType.PARAGRAPH, new_block)

    def test_block_to_blocktype_ordered_list_bait_5(self):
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
