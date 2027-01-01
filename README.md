# 🎆 HappyNewYear2027 🐍

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Project-Completed-success)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)

A simple, colourful, and animated **Happy New Year 2027** terminal application built with Python.

Welcome the new year with a little creativity and Python programming! This project displays an animated celebration featuring colourful terminal text, randomly generated fireworks, and a typewriter-style welcome message.

> **WELCOME TO 2027!!!** 🎉

---

## 📸 Project Preview

When you execute the application, it clears the terminal, displays a preparation message, launches a colourful fireworks animation, and reveals the main New Year welcome message character by character.

### Main Display

```text
╔══════════════════════════════════════╗
║                                      ║
║          WELCOME TO 2027!!!          ║
║                                      ║
║         HAPPY NEW YEAR!              ║
║                                      ║
╚══════════════════════════════════════╝
```

The actual application displays the message with randomly selected terminal colours and animation effects.

---

## ✨ Features

- **Colourful Terminal Output:** Uses ANSI escape sequences to display text in different colours.
- **Fireworks Animation:** Generates random fireworks patterns using different symbols and colours.
- **Typewriter Effect:** Displays the welcome message one character at a time.
- **Automatic Screen Clearing:** Clears the terminal before the celebration begins.
- **Cross-Platform Compatibility:** Supports Windows, Linux, and macOS terminals.
- **Lightweight Application:** Requires no external Python libraries or third-party dependencies.
- **Beginner-Friendly Codebase:** Uses simple Python concepts and functions with detailed inline comments.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| `os` | Operating system interaction and terminal clearing |
| `time` | Animation delays and timing |
| `random` | Random selection of colours and fireworks symbols |
| `sys` | Controlled terminal output and character-by-character printing |
| ANSI Escape Codes | Terminal text colours and formatting |

All the modules used in this project are part of Python's standard library.

---

## 📋 Requirements

Before running this project, ensure you have the following:

1. **Python 3.8 or later** installed on your computer.
2. A terminal or command-line interface that supports ANSI escape codes.
3. Git installed (optional, but required if you want to clone the repository).

You can download Python from the official website:

[Download Python](https://www.python.org/downloads/)

To verify that Python is installed, run:

```bash
python --version
```

On some systems, you may need to use:

```bash
python3 --version
```

---

## 🚀 Getting Started

Follow the instructions below to download and run the application locally.

### 1. Clone the Repository

Open your terminal and execute:

```bash
git clone https://github.com/Oluwadunsindavid/HappyNewYear.git
```

### 2. Navigate to the Project Directory

```bash
cd HappyNewYear
```

### 3. Run the Application

Execute the following command:

```bash
python main.py
```

Alternatively, on systems where Python 3 uses the `python3` command:

```bash
python3 main.py
```

### 4. Enjoy the Celebration! 🎆

Once the program starts, sit back and watch the terminal welcome you into 2027!

**Note:** No `pip install` command or virtual environment is required because the project uses only Python's built-in standard library modules.

---

## 📁 Project Structure

The project follows a simple and easy-to-understand directory structure.

```text
HappyNewYear2027/
│
├── main.py          # Main Python application
├── README.md        # Project documentation
└── LICENSE          # MIT License
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Contains the complete application logic, animations, and welcome message. |
| `README.md` | Provides project information, setup instructions, and usage documentation. |
| `LICENSE` | Defines the permissions and conditions for using and modifying the project. |

---

## 🧠 Concepts Demonstrated

This project provides an opportunity to practise and understand some fundamental Python programming concepts.

| Concept | Implementation |
|---|---|
| Modules and Imports | Importing Python's built-in modules |
| Variables and Constants | Storing colours and formatting codes |
| Lists | Managing available colours and animation symbols |
| Functions | Organising application logic into reusable blocks |
| Loops | Iterating through characters and generating fireworks |
| Conditional Expressions | Selecting commands based on the operating system |
| Randomisation | Generating unpredictable fireworks patterns |
| String Formatting | Using Python f-strings |
| Docstrings and Comments | Documenting functions and explaining code |
| Program Entry Point | Using `if __name__ == "__main__":` |

---

## ⚙️ How It Works

The application is organised into four main functions.

### 1. `clear_screen()`

Detects the operating system and executes the appropriate terminal command to clear the screen.

- Windows: `cls`
- Linux/macOS: `clear`

### 2. `fireworks()`

Creates a simple fireworks animation by randomly selecting symbols and colours from predefined lists.

The `random.choice()` function makes each fireworks display slightly different.

### 3. `welcome_message()`

Displays the main New Year message using a typewriter effect.

It loops through the message character by character and applies randomly selected colours using ANSI escape codes.

### 4. `main()`

Controls the execution flow of the application by calling the other functions in the appropriate order.

---

## 🎯 Project Objective

The primary objective of this project is to demonstrate how simple Python programming concepts can be combined to create an interactive and visually appealing terminal application.

It also serves as a fun way to practise:

- Writing reusable Python functions.
- Working with Python's standard library.
- Creating simple terminal animations.
- Formatting terminal output.
- Structuring and documenting a Python project.

---

## 🔮 Possible Future Improvements

Although this project is intentionally simple, there are several ways it could be improved in the future:

- Add more sophisticated fireworks animations.
- Introduce countdown functionality.
- Add background music or sound effects.
- Create a graphical user interface (GUI).
- Allow users to enter their own personalised New Year messages.
- Introduce additional animation styles and effects.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome!

If you would like to contribute:

1. Fork this repository.
2. Create a new branch:

   ```bash
   git checkout -b feature/your-feature
   ```

3. Make your changes.
4. Commit your changes:

   ```bash
   git commit -m "Add: your feature description"
   ```

5. Push your branch:

   ```bash
   git push origin feature/your-feature
   ```

6. Open a Pull Request.

---

## 📄 License

This project is licensed under the MIT License.

You are free to use, copy, modify, distribute, and build upon this project, subject to the conditions of the license.

See the [LICENSE](LICENSE) file for more information.

---

## 👨‍💻 Author

**Akinmuboni Oluadunsin**

Software Engineer | Python Developer | Full-Stack Developer

- GitHub: https://github.com/oluwadunsindavid
- LinkedIn: https://www.linkedin.com/in/oluwadunsin-akinmuboni/
- X (Twitter): https://x.com/oluwadunsindav1

---

## 🎉 A Final Message

A new year brings new opportunities to learn, build, collaborate, and grow.

May 2027 be a year of creativity, consistency, innovation, and remarkable achievements!

**WELCOME TO 2027!!!** 🚀🐍🎆

If you enjoyed this little project, consider giving the repository a ⭐ on GitHub!

Happy Coding! ❤️