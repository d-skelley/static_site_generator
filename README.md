# Static Site Generator

A lightweight, custom static site generator written in Python. This project converts Markdown files into static HTML pages using an HTML node tree representation, recursively generates directory structures, and serves content locally.

## Features

- **Custom Markdown Parser**: Converts Markdown text, headings, code blocks, lists, quotes, and paragraphs into HTML nodes.
- **Inline Delimiter Parsing**: Handles inline Markdown formatting like bold, italic, inline code, links, and images.
- **Recursive Generation**: Walks through a content directory structure and mirrors it in a target public directory as rendered HTML.
- **Static Asset Management**: Automatically copies static files (CSS, images, etc.) to the output directory upon build.

## Project Structure

├── content/ # Markdown content files
├── public/ # Generated static HTML and copied assets
├── static/ # Static assets (images, CSS)
├── src/ # Python source code
│ ├── htmlnode.py # HTML node representations
│ ├── textnode.py # Text node representations and inline parsing
│ ├── block_markdown.py # Block-level markdown parsing
│ └── main.py # Main entry point and generation script
├── template.html # HTML page template
└── main.sh # Build and serve script

## Requirements

Python 3.10+

## Getting Started

Clone the repository:

git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

Build and serve the site:
Run the build script to generate the HTML pages and start a local web server:

./main.sh

## View the site:

Open your browser and navigate to:

http://localhost:8888

## Running Tests

To run the unit test suite:

python3 -m unittest discover -s src
