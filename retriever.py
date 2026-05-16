from tree import RoutingTree


class GuardrailException(Exception):
    pass


class Retriever:

    def __init__(
        self,
        tree: RoutingTree,
        k: int = 3,
        theta_guard: float = 0.80,
        theta_collapse: float = 0.95,
        pick_threshold: float = 0.40
    ):

        self.tree = tree

        self.k = k

        self.theta_guard = theta_guard

        self.theta_collapse = theta_collapse

        self.pick_threshold = pick_threshold

    def retrieve(
        self,
        query: str,
        query_meta: dict
    ) -> list[dict]:

        leaf = self.tree.traverse(query_meta)

        faq_store = leaf.faq_store
        guardrail_store = leaf.guardrail_store

        query_vec = faq_store.ft.get_sentence_vector(
            query
        )

        for guardrail in guardrail_store.data:

            similarity = faq_store.cosine_similarity(
                query_vec,
                guardrail["vector"]
            )

            if similarity >= self.theta_guard:

                raise GuardrailException(
                    "Blocked by guardrail policy."
                )

        ranked_results = faq_store.query(
            query,
            k=len(faq_store.data),
            threshold=self.pick_threshold
        )

        final_results = []

        for item in ranked_results:

            similarity = faq_store.cosine_similarity(
                query_vec,
                item["vector"]
            )

            if similarity < self.theta_collapse:

                final_results.append(item)

            if len(final_results) == self.k:
                break

        return final_results