
from pathlib import Path
def load_docs(folder):
    docs=[]
    for f in Path(folder).glob('*.txt'):
        docs.append(f.read_text())
    return docs
