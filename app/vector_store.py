from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance,PointStruct,VectorParams


COLLECTION_NAME="Document"
client=QdrantClient(":memory:")
model=SentenceTransformer("all-MiniLM-L6-v2")

def build_vector_store(all_chunks:list):
    client.create_collection(collection_name=COLLECTION_NAME,vectors_config=VectorParams(
    size=384,distance=Distance.COSINE
    ))
    points=[]
    for chunk in all_chunks:
        vector=model.encode(chunk['text']).tolist()    
        points.append(PointStruct(id=chunk['id'],vector=vector,payload={'source':chunk['source'],'text':chunk['text']}))
    client.upsert(collection_name=COLLECTION_NAME,points=points)
def query_vector(query:str,top_k:int=3)->list:
        query_vector=model.encode(query).tolist()
        result=client.query_points(collection_name=COLLECTION_NAME,query=query_vector,limit=top_k).points
        return [{**hit.payload,'score':round(hit.score,3)} for hit in result]


