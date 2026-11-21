# price-drop-notifier
**1. Overview**

 Price Drop Notifier is a Python-based web application that helps users track Amazon product prices automatically.
Users can enter a product URL and set their desired target price. The application extracts the current product price, stores product details in a MySQL database, and compares the current price with the target price.
When the current price reaches or falls below the target price, the application sends a Windows desktop notification.
The system also checks saved product prices automatically every 30 minutes using APScheduler.

**2. Objectives**

•	To automate Amazon product price monitoring.
•	To allow users to set their desired target price.
•	To extract product names and current prices.
•	To store product information using MySQL.
•	To compare current prices with target prices.
•	To send desktop notifications when the target price is reached.
•	To reduce manual price checking.

**3. Technologies Used**

Technology	Purpose
Python	Main programming language
Flask	Web application framework
MySQL	Database management
HTML	Webpage structure
CSS	Webpage styling
Requests	Fetching webpage content
BeautifulSoup	Web scraping
Plyer	Desktop notifications
APScheduler	Automatic price checking

**4. Prerequisites**

Before running this project, make sure you have:
•	Python 3 installed.
•	MySQL Server installed.
•	MySQL Workbench installed.
•	Visual Studio Code or another code editor.
•	Google Chrome or another web browser.
•	Internet connection.
•	Required Python packages.

**5. How to Run the Project**

Step 1: Clone the Repository
git clone https://github.com/Nikhithaa-S/price-drop-notifier.git

Step 2: Open the Project Folder
cd price-drop-notifier

Step 3: Create a Virtual Environment
python -m venv venv

Step 4: Activate the Virtual Environment
For Windows PowerShell:
venv\Scripts\Activate

Step 5: Install Required Packages
pip install flask requests beautifulsoup4 mysql-connector-python plyer APScheduler

Step 6: Configure MySQL

1.	Open MySQL Workbench.
2.	Create a database named price_notifier.
3.	Create the required products table.
4.	Add the MySQL connection details in db.py.
5.	Make sure the table includes the alert_sent column.
   
Step 7: Run the Application
python app.py

Step 8: Open the Website
Open your browser and visit:
http://127.0.0.1:5000
Enter an Amazon product URL and target price to start tracking.
Note: Keep the Flask application and computer running for automatic price checking every 30 minutes. Product extraction depends on Amazon webpage availability and structure.

**6. References**
 1. Refer code folder for source code
 2. Refer resources folder for PPT
 
**7. Developed By**

Name: Nikhithaa S

Department: Computer Science and Engineering

Project: Price Drop Notifier

Programming Language: Python
