import pathlib
import sys
import tempfile
import unittest
from zipfile import ZipFile
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"scripts"))
from pptx_inspect import inspect

P="http://schemas.openxmlformats.org/presentationml/2006/main"
A="http://schemas.openxmlformats.org/drawingml/2006/main"
def shape(id,name,text):
    return f'<p:sp><p:nvSpPr><p:cNvPr id="{id}" name="{name}"/></p:nvSpPr><p:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="100" cy="100"/></a:xfrm></p:spPr><p:txBody><a:p><a:r><a:t>{text}</a:t></a:r></a:p></p:txBody></p:sp>'
def fixture(path,reverse=False,transition=False):
    shapes=[shape(1,"cover",""),shape(2,"label","Actual words")]
    if reverse:shapes.reverse()
    with ZipFile(path,"w") as z:
        z.writestr("ppt/slides/slide1.xml",f'<p:sld xmlns:p="{P}" xmlns:a="{A}"><p:cSld><p:spTree>{"".join(shapes)}</p:spTree></p:cSld>'+('<p:transition><p:fade/></p:transition>' if transition else '')+'</p:sld>')
class InspectTests(unittest.TestCase):
    def test_native_presence_and_stack_order(self):
        with tempfile.TemporaryDirectory() as d:
            a,b,c=[pathlib.Path(d)/f"{n}.pptx" for n in ("a","b","c")]
            fixture(a);fixture(b,transition=True);fixture(c,reverse=True)
            x,y,z=[inspect(p)[0] for p in (a,b,c)]
            self.assertFalse(x["native_transition_present"])
            self.assertTrue(y["native_transition_present"])
            self.assertEqual(x["shapes_back_to_front"],y["shapes_back_to_front"])
            self.assertEqual(sorted(s["text"] for s in x["shapes_back_to_front"]),sorted(s["text"] for s in z["shapes_back_to_front"]))
            self.assertNotEqual(x["shapes_back_to_front"],z["shapes_back_to_front"])
if __name__=="__main__":unittest.main()
