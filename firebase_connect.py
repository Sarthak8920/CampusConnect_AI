import os, json
from firebase_admin import credentials, initialize_app

if not firebase_admin._apps:
    firebase_key = json.loads(os.environ["FIREBASE_KEY"])
    cred = credentials.Certificate(firebase_key)
    initialize_app(cred)

db = firestore.client()

def fetch_college_data():
    """Fetch all data from glbitm_data collection."""
    collection_ref = db.collection("glbitm_data")
    docs = collection_ref.stream()

    data = {}
    for doc in docs:
        doc_data = doc.to_dict()
        # Support both 'text' and 'content'
        text = doc_data.get("text") or doc_data.get("content", "")
        if text:
            data[doc.id] = text
        else:
            print(f"⚠️ Missing 'text' or 'content' in document: {doc.id}")
    print(f"✅ Loaded {len(data)} documents from Firestore.")
    return data
