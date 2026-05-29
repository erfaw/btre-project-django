# Real Estate Web Application
A web application built with `Django` framework to learn through the Udemy course [`Udemy – Python Django Dev To Deployment - Brad Traversy`](https://www.udemy.com/course/python-django-dev-to-deployment/).

| [Overview](https://github.com/erfaw/btre-project-django#overview) 
| [How to Run](https://github.com/erfaw/btre-project-django#how-to-run) 
| [ER-Diagram](https://github.com/erfaw/btre-project-django#er-diagram) 
| [What I Learned](https://github.com/erfaw/btre-project-django#what-i-learned) 
| [Screen Shots](https://github.com/erfaw/btre-project-django#screen-shots) 
|

## Overview
This project is a Django-based real estate web application built for a fictional company called BT Real Estate.
The front-end template was **pre-designed** and customized based on the project's requirements.
The application includes a fully functional admin area that allows managing listings, publishing or unpublishing properties, and controlling various sections of the website.

### Key Technologies Used
* Django
* SQLite
* Django Admin Panel
* HTML / CSS / Bootstrap
* Jinja-like Django Template Engine
* Python Virtual Environment (venv)


### ER-Diagram
<table>
    <tr>
        <td width="70%">
            <img src="./assets/er-diagram/er-diagram-dark.jpg" width=100%>
        </td>
        <td>
            <p>
                The application is designed around a relational database structure for managing property listings, realtors, user inquiries, and administrative controls.
                Django ORM was used to model relationships between entities and simplify database operations throughout the project.
            </p>
        </td>
    </tr>
</table>


## How to Run
1. Ensure you have Python installed.

2. Clone the repository: 
    ```
    git clone https://github.com/erfaw/btre-project-django
    ```

3. Make Virtual Environment: 
    ```
    python -m venv .venv
    ```

    then on Git Bash: 
    ```
    source ./.venv/Scripts/activate
    ```

4. Install dependencies: 
    ```
    pip install requirements.txt
    ```

5. Make super-user:
    ```
    python manage.py createsuperuser
    ```

6. Run local (`DEBUG = True`): 
    ```
    python manage.py runserver
    ```

## What I Learned
* Building **full-stack web applications** using `Django`
* Working with Django `Models`, `Views`, `URLs`, and `Templates`
* Using `Django Admin` for **content and listing management**
* Handling `static files`, `template inheritance`, and `reusable components`
* Managing **relational databases** with `Django ORM`
* Creating and managing **virtual environments**
* Structuring larger Django projects more **professionally**

## Screen Shots
<table>
    <tr>
        <th>Home</th>
        <th>About</th>
    </tr>
    <th>
        <img src="./assets/ui-screen-shots/Home-page_1.png" alt="home page screen shot">
        <img src="./assets/ui-screen-shots/Home-page_2.png" alt="home page screen shot">
    </th>
    <th>
        <img src="./assets/ui-screen-shots/About-page_1.png" alt="about page screen shot">
        <img src="./assets/ui-screen-shots/About-page_2.png" alt="about page screen shot">
    </th>
</table>
<table>
    <tr>
        <th>Login</th>
        <th>Register</th>
    </tr>
    <th>
        <img src="./assets/ui-screen-shots/Login-page.png" alt="login page screen shot">
    </th>
    <th>
        <img src="./assets/ui-screen-shots/Register-page.png" alt="register page screen shot">
    </th>
</table>
<table>
    <tr>
        <th>Featured Listings</th>
        <th>Sample Listing</th>
    </tr>
    <th>
        <img src="./assets/ui-screen-shots/Featured-listings-page_1.png" alt="featured listings screen shot">
        <img src="./assets/ui-screen-shots/Featured-listings-page_2.png" alt="featured listings screen shot">
    </th>
    <th>
        <img src="./assets/ui-screen-shots/Sample-listing-page_1.png" alt="sample listing page screen shot">
        <img src="./assets/ui-screen-shots/Sample-listing-page_2.png" alt="sample listing page screen shot">
    </th>
</table>
<table>
    <tr>
        <th>Admin area</th>
        <th>Dashboard</th>
    </tr>
    <th width=50%>
        <img src="./assets/ui-screen-shots/Admin-area-page_1.png" alt="admin area page screen shot">
        <img src="./assets/ui-screen-shots/Admin-area-page_2.png" alt="admin area page screen shot">
    </th>
    <th>
        <img src="./assets/ui-screen-shots/Sample-listing-page_1.png" alt="sample listing page screen shot">
    </th>
</table>