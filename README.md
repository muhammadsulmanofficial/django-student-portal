# Student Portal — Django Web Application

A dynamic Student Portal built with **Python and Django**, where users can submit their personal information, upload profile images and additional documents, and view registered candidates with their complete details.

## 📸 Project Screenshots

### 1. Student Registration Form

Users can enter their personal information, contact details, preferred job cities, and upload optional files.

<p align="center">
  <img src="project-screenshots/student_form.png" width="900" alt="Student Registration Form">
</p>

---

### 2. Form Validation

Django handles server-side form validation to ensure that users submit valid and correct information.

<p align="center">
  <img src="project-screenshots/student_validation.png" width="900" alt="Student Form Validation">
</p>

---

### 3. Candidate Detail

Displays the complete information of a selected candidate, including personal details, contact information, preferred job cities, and uploaded profile image.

<p align="center">
  <img src="project-screenshots/candidate_detail.png" width="900" alt="Candidate Detail">
</p>

---

### 4. User Files Handling

Demonstrates how uploaded profile images and additional documents are handled and stored in separate folders inside Django's media directory.

<p align="center">
  <img src="project-screenshots/user_files_handle.png" width="900" alt="User Files Handling">
</p>

---

## 📖 Overview

The Student Portal is a Django-based web application that allows users to register by submitting their personal information through a form.

After successful submission, the candidate's name automatically appears in the **List of Candidates** section. By clicking on any candidate's name, users can navigate to that candidate's dedicated detail page and view their complete information.

The application uses Django's ModelForm for handling form submissions and saving candidate data into the database. It also supports uploading profile images and additional documents, which are stored on the local disk inside Django's media directory.

## ✨ Features

- 📝 Student Registration Form
- 👤 Personal Information Collection
- 📅 Date of Birth Selection
- ⚧ Gender Selection
- 📍 Address and Location Details
- 📱 Mobile Number and Email Fields
- 🏙️ Multiple Preferred Job Cities Selection
- ✅ Django Server-Side Form Validation
- 📋 Dynamic List of Registered Candidates
- 🔗 Dynamic URL Routing for Candidate Details
- 👤 Individual Candidate Detail Pages
- 🖼️ Profile Image Upload and Handling
- 📄 Additional Document Upload (PDF, DOCX, etc.)
- 📂 Separate Media Folders for Images and Documents
- 💾 Candidate Data Stored in the Database
- 🔙 Navigation Back to Home Page

## ⚙️ How It Works

1. **Candidate Registration:** Users fill out the student registration form with their personal and contact information.
2. **Form Validation:** Django validates the submitted data before saving it.
3. **Database Storage:** Valid candidate information is saved in the database using Django ModelForm.
4. **File Uploading:** Uploaded profile images and additional documents are stored on the local disk inside the media directory.
5. **Candidate Listing:** The registered candidate's name appears dynamically in the List of Candidates.
6. **Dynamic Routing:** Clicking a candidate's name opens a unique detail page using dynamic URL routing.
7. **Candidate Details:** The detail page displays the selected candidate's complete information and profile image.

## 🛠️ Tech Stack

### Backend
- Python
- Django
- Django ModelForm

### Frontend
- HTML5
- Bootstrap

### Database
- SQLite (Django's default database, if unchanged)

### File Handling
- Django FileField / ImageField (as used in the model)
- Django Media Files
- Local File Storage

### Tools
- VS Code
- Git
- GitHub

## 🏗️ Project Structure

The project follows Django's **Model-View-Template (MVT)** architecture.

- **Models:** Define the candidate data structure and database fields.
- **Forms:** Handle user input and ModelForm validation.
- **Views:** Process form submissions, retrieve candidate records, and display candidate details.
- **Templates:** Render the registration form, candidate list, and candidate detail pages.
- **URLs:** Handle application routing, including dynamic candidate detail URLs.
- **Media:** Store uploaded profile images and additional documents.

Example media directory:

```text
media/
│
├── profileimg/
│   └── uploaded_profile_images
│
└── doc/
    └── uploaded_documents
```

## 🚀 Run Locally

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Student-Portal
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## 🎯 What I Learned

- Django MVT Architecture
- Django Models and ModelForm
- Server-Side Form Validation
- Saving Form Data into the Database
- Dynamic URL Routing
- Retrieving Individual Records from the Database
- Displaying Dynamic Data in Templates
- Handling Multiple File Uploads
- Django Media Files Configuration
- Managing Uploaded Images and Documents
- Connecting Frontend Forms with Django Backend

## 👨‍💻 Author

**Muhammad Sulman**

BSIT Student | Frontend Developer & Django Learner

- **GitHub:** [muhammadsulmanofficial](https://github.com/muhammadsulmanofficial)
- **Email:** [muhammadsulmanofficial99@gmail.com](mailto:muhammadsulmanofficial99@gmail.com)

---

⭐ If you like this project, don't forget to give it a star!
