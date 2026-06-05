# Spec: `retrieve()`

**File:** `retriever.py`
**Status:** Spec incomplete — fill in all blank fields before implementing

---

## Purpose

Given a user's natural language query, find the most relevant chunks from the vector store using semantic similarity search. Return them ranked by relevance so that `generate_response()` can use them as context.

---

## Input / Output Contract

**Inputs:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `query` | `str` | The user's natural language question |
| `n_results` | `int` | Maximum number of chunks to return (default: `N_RESULTS` from `config.py`) |

**Output:** `list[dict]`

Each dict in the returned list must contain exactly these keys:

| Key | Type | Description |
|-----|------|-------------|
| `"text"` | `str` | The chunk text |
| `"game"` | `str` | The game name this chunk came from |
| `"distance"` | `float` | Cosine distance score — lower means more similar to the query |

Results should be ordered from most to least relevant (lowest to highest distance). Returns an empty list `[]` if the collection contains no documents.

---

## Design Decisions

*Complete the fields below before writing any code. Use your AI tool in Plan or Ask mode to help you reason through what belongs here — but the decisions are yours.*

---

### Query approach

*Describe how you will use `_collection.query()` to find relevant chunks. What arguments will you pass, and why?*

```
Question 1
the question's embedding?

Question 2

on querying by text as it will convert it to embeddings. My only intuition is that it would be the easiest. when would i want to do it based on embeddings.

Question 3
I think setting n_results to 3 would give me signficant coverage of most relevant results.

Question 4
text
metadata 
distance

Question 5
Im thinking 20 as its still smaller than the min chunk size?

inputs are consumed in one batch




```

---

### Return structure

*Sketch out what one item in your return list looks like as a concrete example. Where does each field come from in the query results?*

```
A list of Dictionary entry for each chunk retrieve that have the chunk game (saved in meta data), distance aka similarity (saved in distnace), and the chunk text saved in the (text)
```

---

### Handling the nested result structure

*`_collection.query()` returns nested lists. Describe what index you need to access to get the actual list of results for a single query, and why the nesting exists.*

```
results[Document][0]
```

---

### Relevance threshold

*Will you filter out results above a certain distance score, or return all `n_results` regardless of how relevant they are? What are the tradeoffs of each approach?*

```
I believe their should be filtering. I think I will test out different distances to fine tune when results become out of context. being too strict reduces wrong answers but also can miss valid instructions
```

---

### Edge cases

*How does your implementation behave when: (a) the collection is empty, (b) the query matches no chunks well, (c) the query matches chunks from multiple games?*

```
a. should return a message that mention rules not found instead of providing the wrong answer

b. similar to a message saying the rule is not found

c. 
During retrival filter games
After retrival inspect metadata
or Ask clarifying questions

if top returned query only listing chunks from that one.
```

---

## Implementation Notes

```
text_[:80] - Slices text n < 80 characters show where n is the number of characters
float_:.3f - Rounds float to 3 decimals
"f{variable 1} text {variable 2}" - f string to do string interpolation
```

**Test query and top result returned:**

```
Query: How do you set up the board in Catan? | Top 3 results
Top result game: Catan
Distance score: 0.380
Does it make sense? [yes as its in specfic referance to Catan]

Query: What happens if you roll a 7 | Top 3 results 
Top result game: Catan
Distance score: 0.481
Does it make sense? [yes as all games mentioned use a dice]

Query: What happens if you roll a Seven | Top 3 results 
Top result game: Catan
Distance score: 0.481
Does it make sense? [yes as all games mentioned use a dice]

Query: How do you craft a furnace | Top 3 results 
Top result game: Clue
Distance score: 0.781
Does it make sense? [yes, this is a minecraft question and distance is >= 7 so that confirms the rule isnt in any book loaded]
```

**One thing about the query results that surprised you:**

```
things like 7 and Seven are recgonized the same. guessing they are embedded with the same value.
```
