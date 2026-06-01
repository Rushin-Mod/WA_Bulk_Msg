import os
import random
import time
from urllib.parse import quote

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

class WhatsAppSender:
    def __init__(self):
        self.driver=None
        self.running=True
    def start_driver(self):
        options = Options()

        # Create absolute profile path
        profile_path = os.path.abspath("chrome_profile")

        options.add_argument(f"--user-data-dir={profile_path}")

        # Fix common Selenium crashes
        options.add_argument("--remote-debugging-port=9222")
        options.add_argument("--no-first-run")
        options.add_argument("--no-default-browser-check")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )
        self.driver.maximize_window()
        self.driver.get("https://web.whatsapp.com/")
    def wait_for_login(self):
        try:
            WebDriverWait(self.driver, 300).until(
                EC.presence_of_element_located((
                    By.XPATH,
                    '//div[@id="pane-side"]'
                ))
            )
            return True
        except:
            return False
    def stop(self):
        self.running=False
    def send_message(self, number, message, attachment_path=None):
        try:

            if attachment_path:
                url = (
                    f"https://web.whatsapp.com/send?"
                    f"phone={number}"
                )
            else:
                url = (
                    f"https://web.whatsapp.com/send?"
                    f"phone={number}&text={quote(message)}"
                )

            self.driver.get(url)

            text_box_xpath = (
                '//div[@aria-placeholder="Type a message"]'
                ' | '
                '//div[@contenteditable="true"][@role="textbox"]'
            )

            WebDriverWait(self.driver, 30).until(
                EC.element_to_be_clickable(
                    (By.XPATH, text_box_xpath)
                )
            )

            time.sleep(random.uniform(2, 4))

            # Attachment flow
            if attachment_path:

                self.attach_file(
                    attachment_path,
                    message
                )

            else:
                chat_box = self.driver.find_element(
                    By.XPATH,
                    text_box_xpath
                )

                chat_box.send_keys(Keys.ENTER)

            time.sleep(random.uniform(2, 5))

            return True, "Success"

        except Exception as e:
            return False, str(e)
    def attach_file(self, file_path, caption=""):
        try:
            time.sleep(2)
            # File input
            file_input = WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located((
                    By.XPATH,
                    '//input[@type="file"]'
                ))
            )
            # Upload file
            file_input.send_keys(file_path)
            # Wait for media preview
            time.sleep(random.uniform(3, 5))
            # Add caption
            if caption:
                caption_box = WebDriverWait(self.driver, 20).until(
                    EC.presence_of_element_located((
                        By.XPATH,
                        '//div[@contenteditable="true"][@role="textbox"]'
                    ))
                )
                caption_box.send_keys(caption)
                time.sleep(random.uniform(1, 2))
            # Send media
            send_button = WebDriverWait(self.driver, 30).until(
                EC.presence_of_element_located((
                    By.XPATH,
                    '//span[@data-icon="send"]'
                ))
            )

            self.driver.execute_script(
                "arguments[0].click();",
                send_button
            )
            time.sleep(random.uniform(2, 4))
        except Exception as e:
            raise Exception(
                f"Attachment failed: {str(e)}"
            )
    def close(self):
        if self.driver:
            self.driver.quit()