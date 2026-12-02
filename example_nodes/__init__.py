"""Example NuraFlow node package.

Nodes subclass framework.BaseNode and are registered with framework.register_nodes.
Each node declares typed inputs/outputs (NodeType) and implements __call__(ctx, *inputs).
Text values may arrive as a single string or a list of strings, so handle both.

Node ids are prefixed with the package name when loaded ("example-nodes.ReverseText").
"""
import lib.nodes._node_framework as framework
from lib.types.context import Context

from .title_card import AsciiTitle


class ReverseText(framework.BaseNode):
    '''
    Reverse Text returns the text with its characters in reverse order.

    If the text is a list, each item is reversed.
    '''
    def __init__(self):
        self.name = "Reverse Text"
        self.description = "Reverses the characters of the text"
        self.inputs = [framework.NodeArg(framework.NodeType.Text, "text")]
        self.outputs = [framework.NodeArg(framework.NodeType.Text, "reversed")]

    def __call__(self, ctx: Context, text: framework.text):
        if isinstance(text, list):
            return [t[::-1] for t in text]
        return text[::-1]


framework.register_nodes([ReverseText, AsciiTitle], category="Example Package")
