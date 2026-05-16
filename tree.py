from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional

from vector_store import VectorStore


@dataclass
class LeafNode:

    faq_store: VectorStore

    guardrail_store: VectorStore


@dataclass
class TreeNode:

    metadata: dict[str, Any]

    children: list['TreeNode'] = field(
        default_factory=list
    )

    default_child: Optional['TreeNode'] = None

    leaf: Optional[LeafNode] = None

    def is_leaf(self) -> bool:

        return self.leaf is not None

    def route(self, query_meta: dict[str, Any]):

        if self.is_leaf():
            return self

        for child in self.children:

            matched = True

            for key, value in child.metadata.items():

                if query_meta.get(key) != value:
                    matched = False
                    break

            if matched:
                return child.route(query_meta)

        if self.default_child:
            return self.default_child.route(query_meta)

        return self


class RoutingTree:

    def __init__(self, root: TreeNode):

        self.root = root

    def traverse(self, query_meta: dict):

        node = self.root.route(query_meta)

        if node.leaf is None:
            raise ValueError(
                "No leaf node reached"
            )

        return node.leaf