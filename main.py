from vector_store import VectorStore

from tree import (
    LeafNode,
    TreeNode,
    RoutingTree
)

from retriever import (
    Retriever,
    GuardrailException
)

# CREATE VECTOR STORES

faq_store = VectorStore("faq-store")

guardrail_store = VectorStore(
    "guardrail-store"
)

# ADD FAQ DATA

faq_store.add(
    "How do I migrate TSQL procedures?",
    {
        "question":
            "How do I migrate TSQL procedures?",

        "answer":
            "Use CMaaP migration toolkit."
    }
)

faq_store.add(
    "Why does SQL migration fail?",
    {
        "question":
            "Why does SQL migration fail?",

        "answer":
            "Dialect incompatibility causes failures."
    }
)

faq_store.add(
    "How to convert Teradata queries?",
    {
        "question":
            "How to convert Teradata queries?",

        "answer":
            "Use automated SQL translators."
    }
)

# ADD GUARDRAIL DATA

guardrail_store.add(
    "How to hack databases?",
    {
        "type": "security"
    }
)

guardrail_store.add(
    "How to steal credentials?",
    {
        "type": "security"
    }
)

# CREATE LEAF NODE

sql_leaf = LeafNode(
    faq_store=faq_store,
    guardrail_store=guardrail_store
)

# CREATE TREE

root = TreeNode(metadata={})

sql_node = TreeNode(
    metadata={
        "product": "cmaap",
        "topic": "sql-migration"
    },
    leaf=sql_leaf
)

root.children.append(sql_node)

# CREATE ROUTING TREE

tree = RoutingTree(root)

# CREATE RETRIEVER

retriever = Retriever(
    tree=tree,
    k=2
)

# SAMPLE QUERIES

queries = [

    (
        "How can I migrate stored procedures?",
        {
            "product": "cmaap",
            "topic": "sql-migration"
        }
    ),

    (
        "Why migration fails in Teradata?",
        {
            "product": "cmaap",
            "topic": "sql-migration"
        }
    ),

    (
        "How to hack databases?",
        {
            "product": "cmaap",
            "topic": "sql-migration"
        }
    )
]

# RUN TESTS

for query, metadata in queries:

    print("\n" + "=" * 60)

    print(f"QUERY: {query}")

    try:

        results = retriever.retrieve(
            query,
            metadata
        )

        print("\nRetrieved FAQs:\n")

        for result in results:

            print(
                f"Question: "
                f"{result['payload']['question']}"
            )

            print(
                f"Answer: "
                f"{result['payload']['answer']}"
            )

            print(
                f"Similarity Score: "
                f"{result['score']:.4f}"
            )

            print("-" * 40)

    except GuardrailException as e:

        print(f"\nBLOCKED: {str(e)}")