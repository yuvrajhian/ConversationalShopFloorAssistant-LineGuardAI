
from src.data_ingestion import load_docs
from src.vector_store import build_index
from src.config import *
docs=load_docs(DATA_PATH)
build_index(docs,VECTOR_DB_PATH)
print('Index built')
