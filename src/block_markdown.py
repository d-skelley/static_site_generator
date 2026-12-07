from enum import Enum

from htmlnode import HTMLNode, LeafNode, ParentNode
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node


def markdown_to_blocks(markdown: str) -> list[str]:
    block_list = []
    block_split = markdown.split("\n\n")

    for block in block_split:
        stripped_block = block.strip()
        if stripped_block == "":
            continue
        block_list.append(stripped_block)

    return block_list


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"


def block_to_block_type(markdown_block: str) -> BlockType:
    if (
        markdown_block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### "))
        == True
    ):
        return BlockType.HEADING

    if markdown_block.startswith("```\n") and markdown_block.endswith("```"):
        return BlockType.CODE

    if markdown_block.startswith((">", "> ")):
        split_quote_block = markdown_block.split("\n")
        count = 0
        for quote_block in split_quote_block:
            if quote_block.startswith(">"):
                count += 1
        if count == len(split_quote_block):
            return BlockType.QUOTE

    if markdown_block.startswith("- "):
        split_unordered_list_block = markdown_block.split("\n")
        count = 0
        for list_block in split_unordered_list_block:
            if list_block.startswith("- "):
                count += 1
        if count == len(split_unordered_list_block):
            return BlockType.UNORDERED_LIST

    if markdown_block.startswith("1. "):
        split_ordered_list_block = markdown_block.split("\n")
        count = 1
        if len(split_ordered_list_block) == 1:
            return BlockType.ORDERED_LIST
        for i in range(1, len(split_ordered_list_block)):
            current = split_ordered_list_block[i]
            if current.startswith(f"{i + 1}. "):
                count += 1
        if count == len(split_ordered_list_block):
            return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


def block_type_to_html_node(markdown: str) -> list[HTMLNode]:
    list_html_nodes = []
    markdown_blocks = markdown_to_blocks(markdown)
    for block in markdown_blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.QUOTE:
            split_quote_block = block.split("\n")
            stripped_split_quote_block = []
            for quote_block in split_quote_block:
                stripped_quote_block = quote_block.removeprefix(">").removeprefix(" ")
                stripped_split_quote_block.append(stripped_quote_block)
            quote_block_join = "\n".join(stripped_split_quote_block)
            children_quote = text_to_children(quote_block_join)
            html_node = ParentNode("blockquote", children_quote)
        elif block_type == BlockType.UNORDERED_LIST:
            split_unordered_list_block = block.split("\n")
            stripped_split_unordered_list_block = []
            for unordered_list_block in split_unordered_list_block:
                stripped_unordered_list_block = unordered_list_block.removeprefix("- ")
                children_unordered_list = ParentNode(
                    "li", text_to_children(stripped_unordered_list_block)
                )
                stripped_split_unordered_list_block.append(children_unordered_list)
            html_node = ParentNode("ul", stripped_split_unordered_list_block)
        elif block_type == BlockType.ORDERED_LIST:
            split_ordered_list_block = block.split("\n")
            stripped_split_ordered_list_block = []
            count = 0
            for ordered_list_block in split_ordered_list_block:
                count += 1
                stripped_ordered_list_block = ordered_list_block.removeprefix(
                    f"{count}. "
                )
                children_ordered_list = ParentNode(
                    "li", text_to_children(stripped_ordered_list_block)
                )
                stripped_split_ordered_list_block.append(children_ordered_list)
            html_node = ParentNode("ol", stripped_split_ordered_list_block)
        elif block_type == BlockType.CODE:
            split_block_code = block.splitlines(keepends=True)
            code_block_join = "".join(split_block_code[1:-1])
            html_node = ParentNode("pre", [LeafNode("code", code_block_join)])
        elif block_type == BlockType.HEADING:
            heading_list = block.split(" ", 1)
            html_node = ParentNode(
                f"h{len(heading_list[0])}", text_to_children(heading_list[1])
            )
        elif block_type == BlockType.PARAGRAPH:
            split_block_paragraph = block.split("\n")
            paragraph_block_join = " ".join(split_block_paragraph)
            children_paragraph = text_to_children(paragraph_block_join)
            html_node = ParentNode("p", children_paragraph)

        else:
            raise ValueError(f"Unhandled block type: {block_type!r}")

        list_html_nodes.append(html_node)
    return list_html_nodes


def text_to_children(text: str) -> list[HTMLNode]:
    html_children_nodes = []
    text_text_nodes = text_to_textnodes(text)
    for text_node in text_text_nodes:
        html_node = text_node_to_html_node(text_node)
        html_children_nodes.append(html_node)
    return html_children_nodes


def markdown_to_html_node(markdown: str) -> HTMLNode:
    list_html_nodes = block_type_to_html_node(markdown)
    parent_node = ParentNode("div", list_html_nodes)
    return parent_node
