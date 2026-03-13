# Temp Converter Pro 

A sleek, real-time bidirectional temperature conversion utility built with Python and the Flet framework. This application instantly converts values between Celsius and Fahrenheit as the user types, providing a seamless and modern user experience without the need for manual submission buttons.

## Key Features
* **Real-Time Conversion:** Utilizes the `on_change` event handler to perform mathematical calculations and update the UI instantly with every keystroke.
* **Two-Way Data Binding:** Users can type in either the Celsius or Fahrenheit input field. The application dynamically detects the active field and updates the opposite one automatically.
* **Intelligent Error Handling:** Includes `try...except` blocks to gracefully handle invalid inputs (e.g. text instead of numbers) by displaying a user-friendly error message without crashing the app.
* **Auto-Clear Functionality:** Automatically clears both input fields and error messages when the user deletes their input, maintaining a clean interface.

## Technologies & Skills Demonstrated
* **Python & Flet Framework:** Designing responsive, modern desktop GUIs with Dark Mode support.
* **Event-Driven Programming:** Moving beyond standard button clicks to implement live keystroke listening (`on_change`).
* **String Manipulation:** Replacing commas with dots dynamically to support different localized keyboard inputs (`replace(",", ".")`).
* **Float Formatting:** Using f-strings (`:.1f`) to cleanly format the resulting temperatures to a single decimal place.

## How to Run
Ensure the Flet library is installed on your machine:
   pip install flet
