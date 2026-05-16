## FULL DESIGN DOC

```markdown
# DESIGN DOCUMENT

# 1. Architecture

The system consists of:

- Recursive routing tree
- FAQ vector stores
- Guardrail vector stores
- Retrieval pipeline
- LLM integration layer

# 2. Tree Traversal

Traversal is recursive.

Base case:
- stop when leaf node reached

Recursive case:
- recursively traverse matching child

Fallback:
- use default_child when no match exists

# 3. Complexity Analysis

## Tree Traversal

O(depth × branching_factor)

## Guardrail Check

O(G × D)

Where:
- G = number of guardrails
- D = vector dimension

## FAQ Ranking

O(F × D)

Where:
- F = number of FAQs

## Collapse Filter

O(F)

## Total Complexity

O(depth*b + G*D + F*D)

# 4. Space Complexity

Tree:
O(N)

FAQ Storage:
O(F × D)

Guardrail Storage:
O(G × D)

# 5. Bottlenecks

Main bottleneck:
- linear vector scan

Second bottleneck:
- repeated vector similarity computation

# 6. Scaling Strategy

## ANN Index

Use:
- HNSW
- IVF
- Product Quantization

## Sharding

Shard by:
- tenant
- domain
- product

## Multi-Tenant Isolation

Each tenant gets:
- separate tree
- separate vector stores

## Caching

Cache:
- query vectors
- top retrieval results

# 7. Collapse Filter Design

theta_collapse = 0.95

Reason:
- removes near duplicate FAQs
- avoids verbatim retrieval

If FAQs become insufficient:
- return remaining available FAQs

# 8. Guardrail Limitations

Possible bypasses:
- adversarial wording
- obfuscation
- semantic drift

Improvements:
- classifier model
- regex filtering
- policy engine
- hybrid moderation system