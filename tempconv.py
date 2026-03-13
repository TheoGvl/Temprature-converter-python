import flet as ft

def main(page: ft.Page):
    # Basic window setup
    page.title = "Temp Converter Pro"
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = 450
    page.window.height = 350
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 40

    # --- UI Elements ---
    title = ft.Text("Temperature Converter 🌡️", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.ORANGE_400)
    error_message = ft.Text("", color=ft.Colors.RED_400, size=14)

    # --- Logic: Celsius to Fahrenheit ---
    def update_from_celsius(e):
        # If the user clears the box, clear the other box too
        if not celsius_input.value:
            fahrenheit_input.value = ""
            error_message.value = ""
            page.update()
            return

        try:
            # Replace comma with dot just in case the user types "36,5"
            c = float(celsius_input.value.replace(",", "."))
            # The Math Formula: (C * 9/5) + 32
            f = (c * 9/5) + 32
            
            # Update the Fahrenheit box automatically with 1 decimal point
            fahrenheit_input.value = f"{f:.1f}"
            error_message.value = "" # Clear any previous errors
            
        except ValueError:
            # If they type a letter instead of a number
            fahrenheit_input.value = ""
            error_message.value = "Please enter valid numbers only."
            
        page.update()

    # --- Logic: Fahrenheit to Celsius ---
    def update_from_fahrenheit(e):
        # If the user clears the box, clear the other box too
        if not fahrenheit_input.value:
            celsius_input.value = ""
            error_message.value = ""
            page.update()
            return

        try:
            f = float(fahrenheit_input.value.replace(",", "."))
            # The Math Formula: (F - 32) * 5/9
            c = (f - 32) * 5/9
            
            # Update the Celsius box automatically
            celsius_input.value = f"{c:.1f}"
            error_message.value = ""
            
        except ValueError:
            celsius_input.value = ""
            error_message.value = "Please enter valid numbers only."
            
        page.update()

    # --- Input Fields ---
    celsius_input = ft.TextField(
        label="Celsius (°C)",
        width=150,
        text_align=ft.TextAlign.CENTER,
        on_change=update_from_celsius
    )

    fahrenheit_input = ft.TextField(
        label="Fahrenheit (°F)",
        width=150,
        text_align=ft.TextAlign.CENTER,
        on_change=update_from_fahrenheit
    )

    # Put the text fields side by side with an equals sign in the middle
    inputs_row = ft.Row(
        [
            celsius_input, 
            ft.Text("=", size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_500), 
            fahrenheit_input
        ], 
        alignment=ft.MainAxisAlignment.CENTER
    )

    # Add everything to the page
    page.add(
        title,
        ft.Divider(height=30, color="transparent"),
        inputs_row,
        ft.Divider(height=10, color="transparent"),
        error_message
    )

ft.run(main)