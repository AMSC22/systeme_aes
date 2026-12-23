# AES Encryption in Python — Custom Implementation

A personal implementation of the **Advanced Encryption Standard (AES)** in Python, developed from scratch without relying on prebuilt AES encryption functions.

The implementation is accompanied by a graphical user interface built with Tkinter, allowing users to encrypt and decrypt text and `.txt` file contents.

## Features

- Custom implementation of the AES algorithm.
- Text encryption and decryption.
- Encryption and decryption of `.txt` file contents.
- Desktop graphical interface built with Tkinter.

## Technical Stack

- Python
- Tkinter

## Learning Objectives

This project was built to explore:

- The internal operations of a symmetric encryption algorithm.
- The implementation of cryptographic transformations in Python.
- The relationship between cryptographic logic and a graphical interface.
- File handling and text encoding in an encryption workflow.

## Current Status and Security Disclaimer

This project is intended for educational purposes and personal experimentation.

- The implementation has not undergone an independent security audit.
- Its security and interoperability have not been independently established.
- It should **not be used to protect sensitive data in production**.

A custom implementation of AES is not automatically secure merely because it implements the algorithm. Production cryptography also requires careful handling of keys, modes of operation, authentication, randomness and other security considerations.

## Prerequisites

- Python 3
- Tkinter, usually included with standard Python installations; some Linux distributions package it separately.

## Installation

Clone the repository:

```bash
git clone https://github.com/amsc22/systeme_aes.git
cd systeme_aes
```

## Running the Application

If the application entry point is `main.py`, run:

```bash
python main.py
```

If the entry point has another name, replace `main.py` with the actual filename.

## Author

**Azangmo Cédric**

- GitHub: [@amsc22](https://github.com/amsc22)
- Portfolio: [cedric-dev.netlify.app](https://cedric-dev.netlify.app/)

## Application Preview

![systeme_aes](screenshots/aes-interface.png)

![systeme_aes](screenshots/encryption-example.png)

![systeme_aes](decryption-example.png)
screenshots/encryption-example.PNG
