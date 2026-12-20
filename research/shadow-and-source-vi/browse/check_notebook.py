"""Validate the downloaded Colab document offline, without executing a cell."""
import ast,hashlib,json,re,sys
from pathlib import Path
import nbformat
def check():
    f,=Path('.').glob('*.ipynb')
    raw=f.read_bytes()
    doc=nbformat.reads(raw.decode('utf-8'),as_version=4)
    nbformat.validate(doc)
    cells=[x for x in doc.cells if x.cell_type=='code']
    assert cells and not [o for c in cells for o in c.outputs if o.output_type=='error']
    text='\n'.join(c.source for c in cells)
    vals={}
    for c in cells:
        for node in ast.parse(c.source).body:
            if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and isinstance(node.value,ast.Constant):
                vals[node.targets[0].id]=node.value.value
    for i,folder in enumerate(('pack_1_scaling','pack_2_positions','pack_3_handoff'),1):
        p=Path(folder)
        digest=hashlib.sha256((p/'manifest.json').read_bytes()).hexdigest()
        assert "assert root"+str(i)+"=='"+digest+"'" in text
        assert 'launch_pack(base'+str(i)+',root'+str(i) in text
        protocol=(p/'PROTOCOL.md').read_text(encoding='utf8').strip()
        assert protocol in text
        for path in p.glob('*.py'):
            assert vals['src_'+path.stem].encode()==path.read_bytes(),path
    print('Notebook matches all 3 frozen programs, protocols and root assertions.')
    print(len(cells),'code cells,',sum(len(c.outputs) for c in cells),'saved outputs, SHA-256',hashlib.sha256(raw).hexdigest())
    print('Execution counts',[c.execution_count for c in cells])
    print('Suspicious authentication strings',len(re.findall(rb'(?:hf_[a-zA-Z0-9]{25,}|sk-[a-zA-Z0-9]{30,}|ya29[.][a-zA-Z0-9_-]{18,}|-----BEGIN PRIVATE KEY-----|Bearer [A-Za-z0-9._-]{15,})',raw)))
if __name__=='__main__':check()
