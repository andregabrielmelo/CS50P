# ExpensesView

#### Video Demo: <[Video](https://youtu.be/dPqB57aLth0)>

#### Description:

The application made in this final project is designed to help users manage and analyze their expenses.

##### Pages

###### Register

Allows new users to create an account.

###### Login

Enables users to log in to access their account.

###### Home

Displays the user's name along with the total sum of all their expenses.

###### Expenses

A table view of all expenses with the following columns:

- `Category`, which indicates what the transaction is associated with (e.g., Food, Transport).
- `Amount`, which shows the total amount of the expense.
- `Date`, which has the exact moment the expense was incurred.
- `Description`, which can have a detailed explanation of the expense.

Users can add new expenses and delete existing ones on this page. The table supports pagination, displaying 10 expenses per page.

###### Analysis

Offers visual insights into user spending patterns. :

- A donut chart showing the distribution of expenses by category.
- A list highlighting the user's top 5 expenses.

#### Database Models

##### Category

Represents the category of an expense. Default categories include:

- Food, Transport, Entertainment, Health, Gym, Education, Clothing, Utilities, Rent, Other.

**Attributes**:

1. `id`: Unique identifier.
2. `name`: Name of the category.

##### User

Represents a registered user of the application.

**Attributes**:

1. `id`: Unique identifier.
2. `username`: Username for login.
3. `email`: User's email address.
4. `password_hash`: Encrypted password for authentication.
5. `about_me`: Short description about the user.
6. `last_seen`: Timestamp of the user's last activity.
7. `token`: Token for API authentication.
8. `token_expiration`: Expiration time for the authentication token.

##### Expense

Represents an expense entry.

**Attributes**:

1. `id`: Unique identifier.
2. `date`: Date of the expense.
3. `amount`: Amount of the expense.
4. `category`: The category associated with the expense (e.g., Food, Transport).
5. `description`: Detailed description.
6. `user_id`: Reference to the user who created the expense.

#### API Features

**Pagination**:
The application uses a `PaginatedAPIMixin` class to paginate results, making it easier to handle large datasets.

**Expense Verification**:
Verifies the completeness and validity of expense data before adding it to the database.

#### Technologies

1. **Flask**

   - A lightweight Python web framework used to build the application's backend.

2. **Jinja**

   - A templating engine for rendering dynamic HTML pages.

3. **SQLite**
   - A compact relational database used for managing user and expense data locally.

#### Directory structure

##### Root

**.flaskenv**

File that contains flask environment variables. In this project, it is onlye used the `FLASK_APP=main.py` to indicate the main file of the app for flask, and the `FLASK_DEBUG=1` to run in debugging mode.

**app.db**

Stores application data, including tables for categories, users, and expenses.

**config.py**

Keeps the necessary configurations for the applications to run smoothly. This file contains a secret key for the developers, and the URI for the database. These are loaded from environment variables, and both have a default value for when there is no enviorement variables.

**create_fake_data.py**

Generates fake data for testing the application, utilizing the Faker package.

**main.py**

File where the app is initialized and everything is connected.

**project.py**

It is a version of the ExpensesView for the terminal.

**requirements.txt**

All the packages used in the application.

**test_project.py**

Test the `project.py` file so it does not have any incosistences.

###### migrations

It is a directory to keep the migrations related files of the database.

###### logs

Contains the logs of the application, with a timestamp and a short description of the problem.

###### app

**models.py**

Defines the database table models, their attributes, and related functions.

**auth**

Directory that contains all files related to authentication within the application. Contains routes and forms for user registration and login.

**errors**

Directory that have files related to errors in the application. Contains handlers to manage application errors.

**main**

Directory that contains the main files of the application, routes and forms for expense management..

**static**

Keeps statics files. In this application, we are only keeping a `styles.css` file here.

**templates**

Directory for all the HTML pages.

#### How to Run the Project

1. Clone the repository and navigate to its directory

- git clone <repository_url>
- cd <repository_directory>

2. Set up a virtual environment

- python3 -m venv venv
- source venv/bin/activate

3. Install dependencies listed in `requirements.txt`

- pip install <dependency_name>

4. Set up the database

- flask db init
- flask db migrate -m "Initial migration."
- flask db upgrade

5. Run the application

- flask run

6. Access the application at http://127.0.0.1:5000

#### Future Improvements

- Add support for multi-currency transactions.
- Implement budget tracking and alerts.
- Add advanced filtering and sorting options for expenses.
- Make it possible to export all the user expenses in a file.
- Implement an API to fully utilize the user's expenses data in other applications.
