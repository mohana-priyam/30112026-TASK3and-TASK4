import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


BASE_DIR = Path(__file__).resolve().parent.parent
CHUNKS_FILE = BASE_DIR / "data" / "chunks.json"


class Retriever:
    def __init__(self):
        with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
            self.chunks = json.load(file)

        self.documents = [chunk["text"] for chunk in self.chunks]

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english"
        )

        self.document_vectors = self.vectorizer.fit_transform(
            self.documents
        )

    def search(self, question, top_k=5):
        question_vector = self.vectorizer.transform([question])

        scores = cosine_similarity(
            question_vector,
            self.document_vectors
        )[0]

        ranked_indices = scores.argsort()[::-1][:top_k]

        results = []

        for index in ranked_indices:
            chunk = self.chunks[index]

            results.append({
                "text": chunk["text"],
                "metadata": chunk["metadata"],
                "score": float(scores[index])
            })

        return results


if __name__ == "__main__":
    retriever = Retriever()

    question = "How many casual leave days are employees eligible for?"

    results = retriever.search(question)

    print("\nRETRIEVAL RESULTS")
    print("=" * 50)

    for rank, result in enumerate(results, start=1):
        print(f"\nRank: {rank}")
        print(f"Source: {result['metadata']['source']}")
        print(f"Score: {result['score']:.4f}")
        print(f"Text: {result['text']}")

