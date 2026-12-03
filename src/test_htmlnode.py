import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_repr(self):
        child_one = HTMLNode("span", "child one")
        child_two = HTMLNode("b", "child two")
        node = HTMLNode(
            "p",
            "this is html text",
            [child_one, child_two],
            {
                "href": "https://www.google.com",
                "target": "_blank",
            },
        )

        self.assertEqual(
            "HTMLNode(p, this is html text, children: ["
            "HTMLNode(span, child one, children: None, None), "
            "HTMLNode(b, child two, children: None, None)"
            "], {'href': 'https://www.google.com', 'target': '_blank'})",
            repr(node),
        )

    def test_repr_default(self):
        node = HTMLNode()
        self.assertEqual("HTMLNode(None, None, children: None, None)", repr(node))

    def test_props_to_html(self):
        node = HTMLNode(
            props={
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )
        self.assertEqual(
            ' href="https://www.google.com" target="_blank"',
            node.props_to_html(),
        )


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_p2(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(), '<a href="https://www.google.com">Click me!</a>'
        )

    def test_leaf_to_html_none_tag(self):
        node = LeafNode(None, "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), "Click me!")

    def test_leaf_to_html_none_value(self):
        node = LeafNode("a", None, {"href": "https://www.google.com"})
        with self.assertRaises(ValueError):
            node.to_html()


class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_many_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>",
        )

    def test_to_html_with_props(self):
        node = ParentNode(
            "h2",
            [
                LeafNode(
                    "b",
                    "Bold text",
                    {
                        "href": "https://www.google.com",
                        "target": "_blank",
                    },
                ),
                LeafNode(
                    None,
                    "Normal text",
                    {
                        "href": "https://www.google.com",
                        "target": "_blank",
                    },
                ),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
            {
                "href": "https://www.google.com",
                "target": "_blank",
            },
        )
        self.assertEqual(
            node.to_html(),
            '<h2 href="https://www.google.com" target="_blank"><b href="https://www.google.com" target="_blank">Bold text</b>Normal text<i>italic text</i>Normal text</h2>',
        )

    def test_to_html_no_children(self):
        node = ParentNode("b", None, {"href": "https://www.google.com"})
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_no_tag(self):
        child_one = HTMLNode("span", "child one")
        child_two = HTMLNode("b", "child two")
        node = ParentNode(
            None, [child_one, child_two], {"href": "https://www.google.com"}
        )
        with self.assertRaises(ValueError):
            node.to_html()


if __name__ == "__main__":
    unittest.main()
