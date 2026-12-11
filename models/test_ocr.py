from image_processing.screenshot_reader import read_screenshot

image_path = (
        r"C:\Users\DELL\OneDrive\Pictures\Screenshots\error_test.png"
)

result = read_screenshot(image_path)

print("\nEXTRACTED TEXT")
print("------------------------------")
print(result)