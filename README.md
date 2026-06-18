# Caesar Cipher

A simple Python command-line project that can encode and decode messages using the Caesar Cipher technique.

## About the Project

This project takes a message from the user and shifts each letter by a selected number. It can be used to encrypt a message or decrypt it back to the original text.

The program also includes an ASCII art logo from `art.py` and allows the user to run the cipher again without restarting the program.

## Features

* Encode messages
* Decode messages
* Custom shift number
* Repeats until the user chooses to stop
* Handles alphabet wrapping using modulo
* Includes logo using `art.py`

## How It Works

The Caesar Cipher shifts each letter forward or backward in the alphabet.

Example:

```text
Message: yashu
Shift: 12
Encoded result: kmetg
```

If the shift goes past `z`, the program wraps around to the beginning of the alphabet.

## Project Structure

```text
Caesar-Cipher/
├── main.py
├── art.py
└── README.md
```

## Requirements

This project uses only standard Python. No extra packages are required.

You need:

```text
Python 3
```

## How to Run

Open Terminal and go to the project folder:

```bash
cd path/to/your/project
```

Run the program:

```bash
python main.py
```

If your file has a different name, replace `main.py` with your file name.

## Example Usage

```text
Type 'encode' to encrypt, type 'decode' to decrypt: encode
Type your message: yashu
Type the shift number: 12
Your encode is: kmetg
Do you want to run it again? Type yes or no: no
Goodbye
```

## Files

### `main.py`

Contains the main Caesar Cipher logic, user inputs, encode/decode function, and repeat loop.

### `art.py`

Contains the logo that is imported and printed when the program starts.

Example:

```python
from art import logo

print(logo)
```

## What I Learned

While building this project, I practiced:

* Python functions
* Lists
* Loops
* If/else conditions
* User input
* String methods like `.lower()`
* Importing from another Python file
* Using `%` modulo for alphabet wrapping

## Author

Created by Yashu Kumar.
