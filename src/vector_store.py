
import os,pickle,faiss
from sentence_transformers import SentenceTransformer
EMB=SentenceTransformer('all-MiniLM-L6-v2')
def build_index(chunks,path):
    vecs=EMB.encode(chunks)
    idx=faiss.IndexFlatL2(len(vecs[0]))
    idx.add(vecs)
    faiss.write_index(idx,f'{path}/index.faiss')
    pickle.dump(chunks,open(f'{path}/chunks.pkl','wb'))
def search(query,path,k=3):
    idx=faiss.read_index(f'{path}/index.faiss')
    chunks=pickle.load(open(f'{path}/chunks.pkl','rb'))
    q=EMB.encode([query])
    _,I=idx.search(q,k)
    return [chunks[i] for i in I[0]]
