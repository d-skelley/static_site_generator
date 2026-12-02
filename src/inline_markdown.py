import re

from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        split_nodes = []
        list_split_nodes = old_node.text.split(delimiter)

        if len(list_split_nodes) % 2 == 0:
            raise ValueError("invlid markdown syntax, section not closed")

        for i in range(len(list_split_nodes)):
            if list_split_nodes[i] == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(list_split_nodes[i], TextType.TEXT))
            else:
                split_nodes.append(TextNode(list_split_nodes[i], text_type))

        new_nodes.extend(split_nodes)

    return new_nodes


def extract_markdown_images(text: str) -> list[tuple]:
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches


def extract_markdown_links(text: str) -> list[tuple]:
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

    return matches
