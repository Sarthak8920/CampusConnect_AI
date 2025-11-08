import os
import json
import firebase_admin
from firebase_admin import credentials, firestore

# Initialize Firebase only once
if not firebase_admin._apps:
    try:
        # Load from environment variable (for Render)
        if "FIREBASE_KEY" in os.environ:
            firebase_key = json.loads(os.environ["FIREBASE_KEY"])
            cred = credentials.Certificate(firebase_key)
        else:
            # Local fallback (for local testing)
            cred = credentials.Certificate("firebase_key.json")

        firebase_admin.initialize_app(cred)
        print("✅ Firebase initialized successfully.")
    except Exception as e:
        print(f"❌ Firebase initialization failed: {e}")

# Create Firestore client
db = firestore.client()

def fetch_college_data():
    """Fetch all data from glbitm_data collection."""
    try:
        collection_ref = db.collection("glbitm_data")
        docs = collection_ref.stream()

        data = {}
        for doc in docs:
            doc_data = doc.to_dict()
            text = doc_data.get("text") or doc_data.get("content", "")
            if text:
                data[doc.id] = text
            else:
                print(f"⚠️ Missing 'text' or 'content' in document: {doc.id}")

        print(f"✅ Loaded {len(data)} documents from Firestore.")
        return data

    except Exception as e:
        print(f"❌ Error fetching data from Firestore: {e}")
        return {}
