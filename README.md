# Smart ATM Machine

A Python-based ATM simulation that demonstrates Object-Oriented Programming (OOP) concepts and web application development using Flask.

## Features

- Account holder authentication using name and PIN
- Deposit money
- Withdraw money
- Check account balance
- Insufficient balance validation
- Withdrawal limit of Rs. 10,000 per transaction
- Session-based login and logout
- Web-based user interface
- Command-line ATM interface

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Git and GitHub

## OOP Concepts Implemented

- **Class and Object:** Represents bank accounts.
- **Encapsulation:** Protects the account balance using private attributes.
- **Inheritance:** SavingsAccount inherits from BankAccount.
- **Abstraction:** Uses abstract classes and methods.
- **Polymorphism:** Implements method overriding for withdrawals.

## Project Structure

```text
smart-atm-machine/
├── Static/
│   └── atm-bg2.jpg
├── atm.py
├── atm_web.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/sanjaithselva/smart-atm-machine.git
```

2. Navigate to the project folder:

```bash
cd smart-atm-machine
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Run the web application:

```bash
python atm_web.py
```

5. Open the following URL in your browser:

http://127.0.0.1:5001

## Demo Login

- Account holder: Sanjaith
- Demo PIN: 1234
- Initial balance: Rs. 5,000

## Learning Outcomes

- Understanding core OOP principles
- Developing web applications using Flask
- Handling user input and validation
- Implementing basic session management
- Managing source code using GitHub

## Future Enhancements

- Database integration
- Multiple user accounts
- Transaction history
- Secure PIN storage
- Improved user interface
- Cloud deployment

## Disclaimer

This project is an educational ATM simulation.
It uses demo credentials and in-memory account data.
It is not intended for real financial transactions.

## Author

Sanjaith

B.Sc. Computer Science Student
