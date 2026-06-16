import time
from appium import webdriver
from appium.options.android import UiAutomator2Options

# 1. Configure the device details
options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.device_name = "RZCRA096ZGM"  # <-- CHANGE THIS to your emulator name or real device ID

# 2. Connect to the Appium Server (ensure the server is running!)
driver = webdriver.Remote('http://localhost:4723', options=options)

print("Session started. Swiping in 3 seconds...")
time.sleep(3)

# 3. Perform the Swipe Action (e.g., Swipe Up from Bottom to Top)
screen_size = driver.get_window_size()
start_x = screen_size['width'] // 2  # Center horizontally
start_y = screen_size['height'] * 4 // 5  # Near bottom
end_y = screen_size['height'] // 5    # Near top

driver.swipe(start_x, start_y, start_x, end_y, duration=800)
print("Swipe performed successfully!")
time.sleep(2)
driver.quit()