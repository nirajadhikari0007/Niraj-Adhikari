from selenium import webdriver
from selenium.webdriver.common.by import By
import time, random, string

# ------------------- Helper Functions -------------------

def random_string(length=6):
    return ''.join(random.choices(string.ascii_letters, k=length))

def random_email():
    return "test" + ''.join(random.choices(string.ascii_lowercase, k=4)) + "@mail.com"

def random_phone():
    return random.choice(['97', '98']) + ''.join(random.choices(string.digits, k=8))

def random_password():
    # 1 uppercase, 1 lowercase, 1 number, 1 special char + remaining random
    return (
        random.choice(string.ascii_uppercase) +
        random.choice(string.ascii_lowercase) +
        random.choice(string.digits) +
        random.choice("@#$%&*!") +
        ''.join(random.choices(string.ascii_letters + string.digits + "@#$%&*!", k=8))
    )

# ------------------- Initialize Chrome -------------------

driver = webdriver.Chrome()
driver.maximize_window()

# ------------------- Automation Script -------------------

try:
    driver.get("https://authorized-partner.netlify.app/login")
    time.sleep(2)

    # Click Sign Up
    driver.find_element(By.XPATH, "//a[contains(text(),'Sign Up')]").click()
    time.sleep(2)

    # Accept Terms and Continue
    driver.find_element(By.ID, "remember").click()
    time.sleep(2)
    driver.find_element(By.XPATH, "//button[text()='Continue']").click()
    time.sleep(2)

    # Form Fill-up
    driver.find_element(By.NAME, "firstName").send_keys(random_string())
    time.sleep(1)
    driver.find_element(By.NAME, "lastName").send_keys(random_string())
    time.sleep(1)
    driver.find_element(By.NAME, "email").send_keys(random_email())
    time.sleep(1)

    # Phone input with validation wait
    phone_input = driver.find_element(By.NAME, "phoneNumber")
    phone_input.send_keys(random_phone())
    time.sleep(7)  # wait for phone validation to complete

    # Password and Confirm Password
    password = random_password()
    driver.find_element(By.NAME, "password").send_keys(password)
    time.sleep(1)
    driver.find_element(By.NAME, "confirmPassword").send_keys(password)
    time.sleep(1)

    # Click Next
    driver.find_element(By.XPATH, "//button[text()='Next']").click()
    time.sleep(2)

    print("Form submitted successfully!")

except Exception as e:
    print("Error:", e)

finally:
    driver.quit()
