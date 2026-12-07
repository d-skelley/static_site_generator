import unittest

from block_markdown import (
    BlockType,
    block_to_block_type,
    markdown_to_blocks,
    markdown_to_html_node,
)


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


class TestBlockTypeToHtmlNode(unittest.TestCase):
    def test_paragraph_block(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_code_block(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_quote_block(self):
        md = """> First line\n> **Second line>**"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>First line\n<b>Second line></b></blockquote></div>",
        )

    def test_unordered_list_block(self):
        md = """- Tea\n- **Coffee**"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>Tea</li><li><b>Coffee</b></li></ul></div>",
        )

    def test_ordered_list_block(self):
        md = """1. Tea\n2. **Coffee**"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>Tea</li><li><b>Coffee</b></li></ol></div>",
        )

    def test_heading_block(self):
        md = """## Hello **world**"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h2>Hello <b>world</b></h2></div>",
        )

    def test_heading_block_1(self):
        md = """# Title"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Title</h1></div>",
        )

    def test_heading_block_6(self):
        md = """###### Small heading"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h6>Small heading</h6></div>",
        )

    def test_mixed_blocks(self):
        md = "# Drinks\n\nPick **one**:\n\n- Tea\n- Coffee"

        html = markdown_to_html_node(md).to_html()

        self.assertEqual(
            html,
            "<div>"
            "<h1>Drinks</h1>"
            "<p>Pick <b>one</b>:</p>"
            "<ul><li>Tea</li><li>Coffee</li></ul>"
            "</div>",
        )

    def test_mixed_lists(self):
        md = """
- This is a list
- with items
- and _more_ items

1. This is an `ordered` list
2. with items
3. and more items

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This is a list</li><li>with items</li><li>and <i>more</i> items</li></ul><ol><li>This is an <code>ordered</code> list</li><li>with items</li><li>and more items</li></ol></div>",
        )


if __name__ == "__main__":
    unittest.main()
