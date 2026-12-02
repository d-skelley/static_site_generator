import unittest

from inline_markdown import (
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_delimiter,
)
from textnode import TextNode, TextType


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_split_nodes_delimiter_wrongtexttype(self):
        node = TextNode("This is text with a `code block` word", TextType.BOLD)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [TextNode("This is text with a `code block` word", TextType.BOLD)],
        )

    def test_split_nodes_delimiter_bold(self):
        node = TextNode("This is text with a **bold block** word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bold block", TextType.BOLD),
                TextNode(" word", TextType.TEXT),
            ],
        )

    def test_split_nodes_delimiter_italic(self):
        node = TextNode("This is text with a _italic block_ word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("italic block", TextType.ITALIC),
                TextNode(" word", TextType.TEXT),
            ],
        )

    def test_split_nodes_delimiter_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ],
        )

    def test_split_nodes_delimiter_multiword(self):
        node = TextNode(
            "This is text with a `code block` word and this is a `second code block`",
            TextType.TEXT,
        )
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word and this is a ", TextType.TEXT),
                TextNode("second code block", TextType.CODE),
            ],
        )

    def test_delim_bold_and_italic(self):
        node = TextNode("**bold** and _italic_", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        new_nodes = split_nodes_delimiter(new_nodes, "_", TextType.ITALIC)
        self.assertListEqual(
            [
                TextNode("bold", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
            ],
            new_nodes,
        )

    def test_split_nodes_delimiter_multinode(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        node2 = TextNode(
            "This is text with a second `code block` word. This is the second node",
            TextType.TEXT,
        )
        new_nodes = split_nodes_delimiter([node, node2], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
                TextNode("This is text with a second ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word. This is the second node", TextType.TEXT),
            ],
        )

    def test_split_nodes__delimiter_uneven(self):
        node = TextNode("This is text with a `code block word", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "`", TextType.CODE)


class ExtractMarkdownImages(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_images2(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and here is a second one ![test](https://i.imgur.com/zjkjOIPD.png)"
        )
        self.assertListEqual(
            [
                ("image", "https://i.imgur.com/zjjcJKZ.png"),
                ("test", "https://i.imgur.com/zjkjOIPD.png"),
            ],
            matches,
        )

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev")], matches)

    def test_extract_markdown_links2(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) and here is a second one [test](https://www.wowlogs.com)"
        )
        self.assertListEqual(
            [
                ("to boot dev", "https://www.boot.dev"),
                ("test", "https://www.wowlogs.com"),
            ],
            matches,
        )

    def test_extract_markdown_linknospace(self):
        matches = extract_markdown_links("[test](https://www.wowlogs.com)")
        self.assertListEqual(
            [
                ("test", "https://www.wowlogs.com"),
            ],
            matches,
        )

    def test_extract_markdown_linktab(self):
        matches = extract_markdown_links("\t[test](https://www.wowlogs.com)")
        self.assertListEqual(
            [
                ("test", "https://www.wowlogs.com"),
            ],
            matches,
        )

    def test_extract_markdown_linkspace(self):
        matches = extract_markdown_links(" [test](https://www.wowlogs.com)")
        self.assertListEqual(
            [
                ("test", "https://www.wowlogs.com"),
            ],
            matches,
        )

    def test_extract_markdown_mix(self):
        matches = extract_markdown_links(
            "This is text with a ![image](https://i.imgur.com/zjjcJKZ.png) and here is a link [test](https://www.wowlogs.com)"
        )
        self.assertListEqual(
            [
                ("test", "https://www.wowlogs.com"),
            ],
            matches,
        )

    def test_extract_markdown_mix2(self):
        matches = extract_markdown_images(
            "This is text with a ![image](https://i.imgur.com/zjjcJKZ.png) and here is a link [test](https://www.wowlogs.com)"
        )
        self.assertListEqual(
            [
                ("image", "https://i.imgur.com/zjjcJKZ.png"),
            ],
            matches,
        )

    def test_extract_markdown_doubles(self):
        matches = extract_markdown_images(
            "This is text with a ![[image]]((https://i.imgur.com/zjjcJKZ.png))"
        )
        self.assertListEqual(
            [],
            matches,
        )

    def test_extract_markdown_doubles2(self):
        matches = extract_markdown_links(
            "Here is a link [[test]]((https://www.wowlogs.com))"
        )
        self.assertListEqual(
            [],
            matches,
        )


if __name__ == "__main__":
    unittest.main()
