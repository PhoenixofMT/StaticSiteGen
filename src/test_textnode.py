import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq_no_url(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_url_string(self):
        node3 = TextNode("This is a text node", TextType.PLAIN, "https://foo.com")
        node4 = TextNode("This is a text node", TextType.PLAIN, "https://foo.com")
        self.assertEqual(node3, node4)

    def test_ne_text(self):
        node = TextNode("This is a text node", TextType.CODE)
        node2 = TextNode("This is a text node!", TextType.CODE)
        self.assertNotEqual(node, node2)

    def test_ne_type(self):
        node3 = TextNode("This is a text node", TextType.ITALIC)
        node4 = TextNode("This is a text node", TextType.IMAGE)
        self.assertNotEqual(node3, node4)

    def test_ne_url(self):
        node5 = TextNode("This is a text node", TextType.PLAIN, "https://foo.com")
        node6 = TextNode("This is a text node", TextType.PLAIN, None)
        self.assertNotEqual(node5, node6)


if __name__ == "__main__":
    unittest.main()
