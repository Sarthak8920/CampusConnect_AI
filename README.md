
# CampusConnect_AI

**CampusConnect_AI** is an AI-powered platform designed to facilitate seamless connections between students, faculty, and campus resources. Built using Python, Streamlit and Firebase, it aims to empower academic communities with features such as real-time communication, insights and resource access.

---

## 🚀 Features

- A simple web app interface using **Streamlit** (see `streamlit_app.py`)  
- Backend connectivity via **Firebase** for authentication, storage, real-time updates (see `firebase_connect.py`)  
- Modular and extensible architecture – you can plug in additional features like job matching, event scheduling, or AI-driven recommendations  
- Lightweight setup: dependencies listed in `requirements.txt`  
- Rapid prototyping focus: get up and running quickly and iterate

---

## 🧱 Project Structure

```

/
├── .gitattributes
├── firebase_connect.py   ← Firebase integration and services
├── streamlit_app.py      ← The main Streamlit app interface
├── requirements.txt      ← Python dependencies

````

- **firebase_connect.py**: Contains functions to handle interactions with Firebase (e.g., user authentication, database reads/writes)  
- **streamlit_app.py**: Entry point for the web app. Builds UI pages, handles user flows, and calls Firebase functions  
- **requirements.txt**: List of packages needed to run the project

---

## ✅ Getting Started

### Prerequisites  
- Python 3.8 or newer  
- A Firebase project (with Authentication + Firestore / Realtime Database configured)  
- (Optional) Virtual environment to isolate dependencies

### Installation & Setup  
1. Clone this repository:  
   ```bash
   git clone https://github.com/Sarthak8920/CampusConnect_AI.git
   cd CampusConnect_AI


2. Create and activate a virtual environment (recommended):

   ```bash
   python3 -m venv venv
   source venv/bin/activate     # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure Firebase:

   * Create a new Firebase project
   * Enable Authentication (e.g., Email/Password)
   * Set up Firestore or Realtime Database
   * Add your Firebase project credentials/config to the project (e.g., update a config file or environment variables in `firebase_connect.py`)
   * Ensure appropriate read/write rules for development environment

5. Run the app:

   ```bash
   streamlit run streamlit_app.py
   ```

6. Open the provided local URL in your browser (e.g., `http://localhost:8501`).

---

## 🎯 Use Cases & Future Enhancements

### Use Cases

* Students can connect with peers, form study groups, access campus announcements
* Faculty/staff can post resources, schedule office hours, monitor participation
* Campus administrators can glean insights on engagement, popular resources, and community sentiment

### Potential Enhancements

* **Job & Training Recommendations**: Use ML to suggest internships, workshops, or training based on student profiles
* **AI-powered Chatbot**: Integrate an NLP-based assistant to answer campus-related questions
* **Community Dashboard**: Visualizations of user engagement, trending topics, and network graphs
* **Mobile App Version**: Extend the platform to Android/iOS for wider accessibility
* **Role-Based Access Control**: More granular permissions for students, faculty, admins
* **Notification Engine**: Send push/email alerts for new posts, deadlines, events

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Firebase (Auth + Firestore or Realtime Database)
* (Possibly) Additional ML/NLP frameworks in future versions

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 👤 Author

**Sarthak Kumar** – Machine Learning Engineer
[GitHub](https://github.com/Sarthak8920) | [LinkedIn]([#](https://www.linkedin.com/in/sarthak-kumar-969496259/)) 

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome!
Feel free to fork the repo, make changes, and submit a pull request.

---

## 📌 Acknowledgements

* Inspired by modern AI-driven educational platforms and community building tools
* Thanks to Streamlit and Firebase for enabling rapid development of prototypes
