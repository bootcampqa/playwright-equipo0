from playwright.sync_api import Page, expect

def test_enviar_formulario_mensaje_obligatorio_vacio(page: Page):
    print("Given la usuaria entra en la página de contacto “Contáctanos | Vida Verde”")
    page.goto("https://web-qa.dev.adalab.es/contact")
    print("When rellena el campo obligatorio nombre")
    page.get_by_role("textbox", name="Nombre *").fill("Marta Diaz")
    print("And rellena el campo obligatorio email")
    page.get_by_role("textbox", name="Email *").fill("test@gmail.com")
    print("And pulsa enviar")
    page.get_by_role("button", name="Enviar Mensaje").click()
    print("Then se muestra el mensaje de error el mensaje es obligatorio")
    expect(page.get_by_text("El mensaje es obligatorio")).to_be_visible()


def test_enviar_formulario_nombre_obligatorio_vacio(page: Page):
    print("Given...")