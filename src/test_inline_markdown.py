import unittest

from inline_markdown import (
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_delimiter,
    split_nodes_image,
    split_nodes_link,
)
from textnode import TextNode, TextType


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_split_nodes_delimiter_wrong_text_type(self):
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

    def test_extract_markdown_link_no_space(self):
        matches = extract_markdown_links("[test](https://www.wowlogs.com)")
        self.assertListEqual(
            [
                ("test", "https://www.wowlogs.com"),
            ],
            matches,
        )

    def test_extract_markdown_link_tab(self):
        matches = extract_markdown_links("\t[test](https://www.wowlogs.com)")
        self.assertListEqual(
            [
                ("test", "https://www.wowlogs.com"),
            ],
            matches,
        )

    def test_extract_markdown_link_space(self):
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


class TestSplitNodesImage(unittest.TestCase):
    def test_split_images_only_image(self):
        node = TextNode(
            "![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def test_split_images_text_in_front(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def test_split_images_text_in_back(self):
        node = TextNode(
            "![image](https://i.imgur.com/zjjcJKZ.png) and bonus text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and bonus text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_images_front_and_back(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and bonus text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and bonus text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_images_double_with_text(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_images_double_end_text(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png) and bonus text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
                TextNode(" and bonus text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_images_double_no_text(self):
        node = TextNode(
            "![image](https://i.imgur.com/zjjcJKZ.png)![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_images_mixed(self):
        node = TextNode(
            "This is a real string with a image ![image](https://i.imgur.com/zjjcJKZ.png) and this is a bait link [to boot dev](https://www.boot.dev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode(
                    "This is a real string with a image ",
                    TextType.TEXT,
                ),
                TextNode(
                    "image",
                    TextType.IMAGE,
                    "https://i.imgur.com/zjjcJKZ.png",
                ),
                TextNode(
                    " and this is a bait link [to boot dev](https://www.boot.dev)",
                    TextType.TEXT,
                ),
            ],
            new_nodes,
        )

    def test_split_images_double_node(self):
        node = TextNode(
            "![image](https://i.imgur.com/zjjcJKZ.png)![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        node2 = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png) and bonus text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node, node2])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
                TextNode(" and bonus text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_images_none(self):
        node = TextNode(
            "This is a test string with no images in it and this is a bait link [this is bait](https://thisisbait.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode(
                    "This is a test string with no images in it and this is a bait link [this is bait](https://thisisbait.com)",
                    TextType.TEXT,
                ),
            ],
            new_nodes,
        )

    def test_split_images_wrong_text_type(self):
        node = TextNode(
            "This is a test string with the wrong test type",
            TextType.BOLD,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode(
                    "This is a test string with the wrong test type",
                    TextType.BOLD,
                ),
            ],
            new_nodes,
        )

    def test_split_images_wrong_text_type2(self):
        node = TextNode(
            "This is a test string with the wrong test type and a bait image ![image](https://i.imgur.com/3elNhQu.png)",
            TextType.BOLD,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode(
                    "This is a test string with the wrong test type and a bait image ![image](https://i.imgur.com/3elNhQu.png)",
                    TextType.BOLD,
                ),
            ],
            new_nodes,
        )

    def test_split_images_wrong_text_type3(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png) and bonus text",
            TextType.TEXT,
        )
        node2 = TextNode(
            "This is a test string with the wrong test type and a bait image ![image](https://i.imgur.com/3elNhQu.png)",
            TextType.BOLD,
        )
        node3 = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png) and bonus text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node, node2, node3])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
                TextNode(" and bonus text", TextType.TEXT),
                TextNode(
                    "This is a test string with the wrong test type and a bait image ![image](https://i.imgur.com/3elNhQu.png)",
                    TextType.BOLD,
                ),
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
                TextNode(" and bonus text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_images_empty_alt_and_url(self):
        node = TextNode("![]()", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("", TextType.IMAGE, ""),
            ],
            new_nodes,
        )

    def test_split_images_empty_list(self):
        new_nodes = split_nodes_image([])
        self.assertListEqual(
            [],
            new_nodes,
        )


class TestSplitNodesLink(unittest.TestCase):
    def test_split_links_only_link(self):
        node = TextNode(
            "[to boot dev](https://www.boot.dev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            ],
            new_nodes,
        )

    def test_split_links_text_in_front(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            ],
            new_nodes,
        )

    def test_split_links_text_in_back(self):
        node = TextNode(
            "[to boot dev](https://www.boot.dev) and bonus text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and bonus text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_text_front_and_back(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and bonus text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and bonus text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_double_with_text(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and here is another one [test](https://www.wowlogs.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and here is another one ", TextType.TEXT),
                TextNode("test", TextType.LINK, "https://www.wowlogs.com"),
            ],
            new_nodes,
        )

    def test_split_links_double_end_text(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and here is another one [test](https://www.wowlogs.com) and bonus text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and here is another one ", TextType.TEXT),
                TextNode("test", TextType.LINK, "https://www.wowlogs.com"),
                TextNode(" and bonus text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_double_no_text(self):
        node = TextNode(
            "[to boot dev](https://www.boot.dev)[test](https://www.wowlogs.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode("test", TextType.LINK, "https://www.wowlogs.com"),
            ],
            new_nodes,
        )

    def test_split_links_mixed(self):
        node = TextNode(
            "This is bait string with a image ![this is a bait image](https://www.thisisabaitimage.com) and this is a real link [to boot dev](https://www.boot.dev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode(
                    "This is bait string with a image ![this is a bait image](https://www.thisisabaitimage.com) and this is a real link ",
                    TextType.TEXT,
                ),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            ],
            new_nodes,
        )

    def test_split_links_double_node(self):
        node = TextNode(
            "[to boot dev](https://www.boot.dev)[test](https://www.wowlogs.com)",
            TextType.TEXT,
        )
        node2 = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and here is another one [test](https://www.wowlogs.com) and bonus text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node, node2])
        self.assertListEqual(
            [
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode("test", TextType.LINK, "https://www.wowlogs.com"),
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and here is another one ", TextType.TEXT),
                TextNode("test", TextType.LINK, "https://www.wowlogs.com"),
                TextNode(" and bonus text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_none(self):
        node = TextNode(
            "This is bait string with a image ![this is a bait image](https://www.thisisabaitimage.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode(
                    "This is bait string with a image ![this is a bait image](https://www.thisisabaitimage.com)",
                    TextType.TEXT,
                ),
            ],
            new_nodes,
        )

    def test_split_links_wrong_text_type(self):
        node = TextNode(
            "This is a test string with the wrong test type",
            TextType.BOLD,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode(
                    "This is a test string with the wrong test type",
                    TextType.BOLD,
                ),
            ],
            new_nodes,
        )

    def test_split_links_wrong_text_type2(self):
        node = TextNode(
            "This is a test string with the wrong test type and this is a bait link [to boot dev](https://www.boot.dev)",
            TextType.BOLD,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode(
                    "This is a test string with the wrong test type and this is a bait link [to boot dev](https://www.boot.dev)",
                    TextType.BOLD,
                ),
            ],
            new_nodes,
        )

    def test_split_links_wrong_text_type3(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and here is another one [test](https://www.wowlogs.com) and bonus text",
            TextType.TEXT,
        )
        node2 = TextNode(
            "This is a test string with the wrong test type and this is a bait link [to boot dev](https://www.boot.dev)",
            TextType.BOLD,
        )
        node3 = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and here is another one [test](https://www.wowlogs.com) and bonus text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node, node2, node3])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and here is another one ", TextType.TEXT),
                TextNode("test", TextType.LINK, "https://www.wowlogs.com"),
                TextNode(" and bonus text", TextType.TEXT),
                TextNode(
                    "This is a test string with the wrong test type and this is a bait link [to boot dev](https://www.boot.dev)",
                    TextType.BOLD,
                ),
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and here is another one ", TextType.TEXT),
                TextNode("test", TextType.LINK, "https://www.wowlogs.com"),
                TextNode(" and bonus text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_empty_url(self):
        node = TextNode("[text]()", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("text", TextType.LINK, ""),
            ],
            new_nodes,
        )

    def test_split_links_empty_list(self):
        new_nodes = split_nodes_link([])
        self.assertListEqual(
            [],
            new_nodes,
        )


if __name__ == "__main__":
    unittest.main()
