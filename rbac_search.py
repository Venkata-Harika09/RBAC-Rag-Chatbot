import re
import chromadb
from sentence_transformers import SentenceTransformer
# -------------------------------------------------
# ROLE HIERARCHY
# -------------------------------------------------
ROLE_HIERARCHY = {
    "Admin": ["Engineering", "Finance", "Marketing", "HR", "C-Level"],
    "C-Level": ["Engineering", "Finance", "Marketing"],
    "Engineering": ["Engineering"],
    "Finance": ["Finance"],
    "Marketing": ["Marketing"],
    "HR": ["HR"],
    "Employee": ["General"]
}

# -------------------------------------------------
# QUERY NORMALIZATION & VALIDATION
# -------------------------------------------------
def normalize_query(query: str) -> str:
    query = query.strip().lower()

    # Reject empty or symbol-only queries
    if not re.search(r"[a-z0-9]", query):
        return ""

    return query

# -------------------------------------------------
# USER ROLE INPUT
# -------------------------------------------------
user_role = input(
    "Enter your role (Admin / C-Level / Engineering / Finance / Marketing / HR / Employee): "
).strip()

if user_role not in ROLE_HIERARCHY:
    print("❌ Invalid role. Access denied.")
    exit()

print(f"✔ Logged in as role: {user_role}")

# -------------------------------------------------
# LOAD VECTOR DATABASE
# -------------------------------------------------
print("\nLoading vector database...")
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_collection("rbac_documents")
print("Total records in DB:", collection.count())

# -------------------------------------------------
# LOAD EMBEDDING MODEL
# -------------------------------------------------
print("\nLoading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# -------------------------------------------------
# ACCEPT & VALIDATE QUERY
# -------------------------------------------------
raw_query = input("\nEnter your search query: ")
query = normalize_query(raw_query)

if not query:
    print("❌ Invalid query: Query cannot be empty or meaningless.")
    exit()

query_embedding = model.encode(query).tolist()

# -------------------------------------------------
# SEMANTIC SEARCH
# -------------------------------------------------
print("\nPerforming semantic search...")
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=10
)

if not results["documents"] or not results["documents"][0]:
    print("❌ No results found for the given query.")
    exit()

# -------------------------------------------------
# SEMANTIC RELEVANCE (GARBAGE QUERY BLOCK)
# -------------------------------------------------
distances = results.get("distances", [[]])[0]
best_distance = min(distances) if distances else 10.0

# 🔑 IMPORTANT: tuned for YOUR dataset
MAX_ACCEPTABLE_DISTANCE = 1.5

if best_distance > MAX_ACCEPTABLE_DISTANCE:
    print("❌ Query does not match any meaningful content.")
    exit()

# -------------------------------------------------
# RBAC FILTERING
# -------------------------------------------------
allowed_departments = ROLE_HIERARCHY[user_role]
filtered_results = []

for i, metadata in enumerate(results["metadatas"][0]):
    if metadata.get("department") in allowed_departments:
        filtered_results.append({
            "document": results["documents"][0][i],
            "metadata": metadata
        })
# -------------------------------------------------
# DISPLAY RESULTS
# -------------------------------------------------
print("\nRBAC-Filtered Search Results:\n")

if not filtered_results:
    print("❌ Access Denied or No authorized documents found for your role.")
else:
    for idx, item in enumerate(filtered_results, 1):
        print(f"Result {idx}:")
        print(item["document"][:300])
        print("Source File:", item["metadata"].get("file_name"))
        print("Department:", item["metadata"].get("department"))
        print("-" * 60)
