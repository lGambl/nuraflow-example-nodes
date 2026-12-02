import pyfiglet  # from this package's requirements.txt

import lib.nodes._node_framework as framework
from lib.types.context import Context
from lib.utils import ensure_list


class AsciiTitle(framework.BaseNode):
    '''
    ASCII Title renders text as a large ASCII-art banner (pyfiglet), e.g. for a title card
    fed into Overlay Text with a monospace font.
    '''
    def __init__(self):
        self.name = "ASCII Title"
        self.description = "Renders text as an ASCII-art banner"
        self.inputs = [framework.NodeArg(framework.NodeType.Text, "text")]
        self.outputs = [framework.NodeArg(framework.NodeType.Text, "banner")]

    def __call__(self, ctx: Context, text: framework.text):
        banners = [pyfiglet.figlet_format(t, font="standard") for t in ensure_list(text)]
        return banners if isinstance(text, list) else banners[0]
