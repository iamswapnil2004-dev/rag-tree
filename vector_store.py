import fasttext
import fasttext.util
import numpy as np

fasttext.util.download_model('en', if_exists='ignore')


class VectorStore:

    def __init__(self, name: str):

        self.name = name

        self.ft = fasttext.load_model("cc.en.300.bin")

        self.data = []

    def add(self, text: str, payload: dict) -> None:
        """
        Vectorize text and store with payload.
        """

        vector = self.ft.get_sentence_vector(text)

        self.data.append({
            "text": text,
            "vector": vector,
            "payload": payload
        })

    def query(
        self,
        text: str,
        k: int,
        threshold: float = 0.0
    ) -> list[dict]:

        qvec = self.ft.get_sentence_vector(text)

        results = []

        for item in self.data:

            score = self.cosine_similarity(
                qvec,
                item["vector"]
            )

            if score >= threshold:

                results.append({
                    "score": score,
                    "payload": item["payload"],
                    "text": item["text"],
                    "vector": item["vector"]
                })

        results.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        return results[:k]

    @staticmethod
    def cosine_similarity(a, b) -> float:

        if len(a) != len(b):
            raise ValueError(
                "Vector dimensions do not match"
            )

        a = np.array(a)
        b = np.array(b)

        norm_a = np.linalg.norm(a)
        norm_b = np.linalg.norm(b)

        if norm_a == 0 or norm_b == 0:
            return 0.0

        similarity = np.dot(a, b) / (
            norm_a * norm_b
        )

        return float(similarity)