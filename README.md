# Story Age Rater - Python Selenium Automation

An automated testing script built with Python and Selenium WebDriver to validate the UI logic of a local web-based Story Age-Rater application using the Firefox browser.

## 📸 Project Screenshots

<p align="center">
  <img width="1000" alt="Terminal Output" src="https://github.com/user-attachments/assets/1dbf831f-1775-42e4-a7f4-87c2ce43154f" />
" />
</p>

<p align="center">
  <img width="1000" alt="Initial UI State" src="https://github.com/user-attachments/assets/f3d990d2-d6d0-4e76-b2d7-3d76688294df"/>
</p>

<p align="center">
  <img width="1000" alt="Input Data" src="https://github.com/user-attachments/assets/dc96732c-b0f1-437a-b9da-1df567f58fb2" />
</p>

<p align="center">
  <img width="1000" alt="Validation Result"src="https://github.com/user-attachments/assets/645cb44c-560a-4762-9167-18ec083b1e49" />
</p>

## ✨ Features
* **Dynamic Path Resolution:** Utilizes Python's `os` and `pathlib` libraries to dynamically resolve local `file:///` URIs, allowing the test to run seamlessly on any machine without hardcoded paths.
* **Cross-Browser Testing:** Implements the Firefox WebDriver (`geckodriver`) to expand test coverage beyond Chrome.
* **Automated UI Interaction:** Locates text inputs and buttons using DOM IDs, inputs string data, and triggers JavaScript validation functions.
* **Console Reporting:** Extracts the dynamic text output from the DOM and prints the validation result directly to the terminal environment.

## 🛠️ Tech Stack
* **Language:** Python 3.14
* **Automation Framework:** Selenium WebDriver
* **Browser Target:** Mozilla Firefox
* **Frontend:** HTML5, CSS, JavaScript (Target Application)

## 🧪 Test Execution Flow
1. Navigates to the local `form.html` file.
2. Locates the `textarea` and inputs the test string: *"Once upon a time, a small cat ran fast."*
3. Clicks the "Analyze Story" button.
4. Reads the updated DOM state and asserts the expected output: **"Suitable for: Ages 3-5"**.
5. Safely terminates the browser session.

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Dharani-dev22/Python-Selenium-Age-Rater.git](https://github.com/Dharani-dev22/Python-Selenium-Age-Rater.git)
   ```

2. **Navigate to the directory:**
   ```bash
   cd Python-Selenium-Age-Rater
   ```

3. **Install Dependencies:**
   Ensure you have Selenium installed in your Python environment:
   ```bash
   pip install selenium
   ```

4. **Execute the script:**
   ```bash
   python AgeRater.py
   ```
