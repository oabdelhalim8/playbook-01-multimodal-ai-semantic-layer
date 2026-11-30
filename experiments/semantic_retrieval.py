from sentence_transformers import SentenceTransformer
from pathlib import Path

model = SentenceTransformer("all-MiniLM-L6-v2")

files = sorted(Path("data/raw/notes").glob("*.txt"))
notes = [f.read_text() for f in files]

embeddings = model.encode(notes)

query = model.encode(["Patient experiencing chest discomfort"])

scores = model.similarity(query, embeddings)[0]
indices = scores.argsort(descending=True)[:3]

for i in indices.tolist():
    print(files[i].name, round(scores[i].item(), 4))
    print(notes[i])