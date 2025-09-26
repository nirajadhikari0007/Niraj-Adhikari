# README – Execution Steps for Selenium Automation Script

## 📌 Overview
This script automates the sign-up form testing on [Authorized Partner](https://authorized-partner.netlify.app/login).  
It randomly generates test data (name, email, phone, password) and submits the form.

---

## ⚙️ Prerequisites
Before running the script, ensure the following are installed on your system:

1. **Python** (≥ 3.8 recommended)  
   Verify installation:
   ```bash
   python --version
   ```

2. **Google Chrome Browser** (latest version)  
   Download: [https://www.google.com/chrome/](https://www.google.com/chrome/)

3. **ChromeDriver** (compatible with your Chrome version)  
   Download: [https://chromedriver.chromium.org/downloads](https://chromedriver.chromium.org/downloads)  
   Ensure `chromedriver` is added to your system PATH.  
   Test with:
   ```bash
   chromedriver --version
   ```

4. **Python Dependencies**  
   Install Selenium:
   ```bash
   pip install selenium
   ```

---

## ▶️ How to Run the Script
1. Save the script file as `signup_automation.py`.

2. Open a terminal/command prompt in the script’s directory.

3. Run the script:
   ```bash
   python signup_automation.py
   ```

4. The script will:
   - Open Chrome
   - Navigate to the login page
   - Click **Sign Up**
   - Accept terms
   - Fill form fields with random data
   - Submit the form

---

## 🛠️ Environment Setup
- **Language**: Python 3  
- **Framework**: Selenium WebDriver  
- **Browser**: Google Chrome (latest)  
- **Driver**: ChromeDriver (matching version of Chrome installed)  

---

## 🔑 Test Data
The script dynamically generates test data for each run:
- **First Name / Last Name** → Random strings (e.g., `AbcXyz`)  
- **Email** → Random emails (e.g., `testabcd@mail.com`)  
- **Phone Number** → Random Nepali-style number starting with `97` or `98` (10 digits total)  
- **Password** → Secure random password (contains uppercase, lowercase, digits, and special characters)

⚠️ *No fixed accounts or external test credentials are required.*

---

## ✅ Expected Output
- Chrome browser opens and signs up with generated credentials.  
- Console shows:
  ```
  Form submitted successfully!
  ```
