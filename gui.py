import flet as ft

def main(page: ft.Page):
    page.window.width = 1120
    page.window.height = 700

    def on_send(e):
        text.value = input_text.value
        input_text.value = ""
        page.update()

    text = ft.Text("計画を立てる")
    input_text = ft.TextField(on_submit=on_send)

    send_button = ft.Button("送信", on_click=on_send)
    page.add(text, input_text, send_button)

ft.run(main)