import pyautogui
import time
import random
import keyboard
import sys
import threading

# Flag to control the main loop
running = True

def check_for_exit():
    global running
    while running:
        if keyboard.is_pressed('tab'):
            print("Tab key pressed. Exiting program...")
            running = False
            break
        time.sleep(0.1)

# Give the user time to switch to the desired window
print("You have 5 seconds to switch to the target window...")
print("Press Tab at any time to exit the program.")
time.sleep(5)

# List of specified keys    
keys = ['ctrl', 'shift', 'capslock', 'esc']

# Get screen size
screen_width, screen_height = pyautogui.size()

# Define the safe zone for mouse movement
def calculate_margins(screen_width, screen_height):
    left_margin = min(200, screen_width // 4)
    right_margin = min(300, screen_width // 4)
    top_margin = min(500, screen_height // 4)
    bottom_margin = min(500, screen_height // 4)

    # Ensure there's always a valid range for mouse movement
    if screen_width - left_margin - right_margin < 100:
        left_margin = right_margin = (screen_width - 100) // 2
    if screen_height - top_margin - bottom_margin < 100:
        top_margin = bottom_margin = (screen_height - 100) // 2

    return left_margin, right_margin, top_margin, bottom_margin

left_margin, right_margin, top_margin, bottom_margin = calculate_margins(screen_width, screen_height)

print(f"Screen size: {screen_width}x{screen_height}")
print(f"Safe zone: Left {left_margin}, Right {right_margin}, Top {top_margin}, Bottom {bottom_margin}")

# Start the thread to check for Tab key press
exit_thread = threading.Thread(target=check_for_exit)
exit_thread.start()

try:
    while running:
        start_time = time.time()
        keyboard_presses = 0
        mouse_actions = 0
        keyboard_target = random.randint(11, 125)
        mouse_target = random.randint(1, 58)

        while time.time() - start_time < 60 and running:  # 1 minute loop
            # Perform both keyboard and mouse actions
            
            # Keyboard action
            if keyboard_presses < keyboard_target:
                random_key = random.choice(keys)
                pyautogui.press(random_key)
                keyboard_presses += 1

            # Mouse action
            if mouse_actions < mouse_target:
                # Move the mouse to a random position within the safe zone
                random_x = random.randint(left_margin, screen_width - right_margin)
                random_y = random.randint(top_margin, screen_height - bottom_margin)
                pyautogui.moveTo(random_x, random_y, duration=0.1)

                # Randomly choose between click, vertical scroll, or horizontal scroll
                mouse_action = random.choice(['click', 'scroll_v', 'scroll_h'])

                if mouse_action == 'click':
                    pyautogui.click()
                elif mouse_action == 'scroll_v':
                    scroll_amount = random.randint(-500, 500)
                    pyautogui.scroll(scroll_amount)
                else:  # scroll_h
                    scroll_amount = random.randint(-500, 500)
                    pyautogui.hscroll(scroll_amount)

                mouse_actions += 1

            # Small delay to prevent excessive CPU usage and allow for simultaneous actions
            time.sleep(0.05)

        print(f"Minute completed: Keyboard presses: {keyboard_presses}, Mouse actions: {mouse_actions}")

except KeyboardInterrupt:
    print("Program interrupted. Exiting...")

finally:
    running = False
    exit_thread.join()
    print("Program has exited.")        