
import os
import uuid
from playwright.sync_api import sync_playwright


def test_AT06_CrearActivoDesdeInterfaz():
    BaseUrl = os.getenv("SNIPEIT_BASE_URL", "http://localhost:8000")
    Usuario = os.getenv("SNIPEIT_WEB_USERNAME")
    Contrasena = os.getenv("SNIPEIT_WEB_PASSWORD")

    assert Usuario, "Falta configurar SNIPEIT_WEB_USERNAME."
    assert Contrasena, "Falta configurar SNIPEIT_WEB_PASSWORD."

    Etiqueta = f"AT06-{uuid.uuid4().hex[:8]}"

    with sync_playwright() as Playwright:
        Navegador = Playwright.chromium.launch(headless=True)
        Pagina = Navegador.new_page()

        try:
            Pagina.goto(f"{BaseUrl}/login")

            Pagina.locator(
                'input[name="username"], input#username, input[type="email"]'
            ).first.fill(Usuario)

            Pagina.locator(
                'input[name="password"], input#password'
            ).first.fill(Contrasena)

            Pagina.locator(
                'button[type="submit"], input[type="submit"]'
            ).first.click()

            Pagina.wait_for_load_state("networkidle")

            assert "/login" not in Pagina.url, "No se pudo iniciar sesión."

            Pagina.goto(f"{BaseUrl}/hardware/create")

            Pagina.locator('input[name="asset_tag"]').fill(Etiqueta)
            Pagina.locator('input[name="name"]').fill(
                "Laptop de prueba desde interfaz"
            )

            Pagina.locator('select[name="model_id"]').select_option("1")
            Pagina.locator('select[name="status_id"]').select_option("2")

            Pagina.locator(
                'button[type="submit"], input[type="submit"]'
            ).first.click()

            Pagina.wait_for_load_state("networkidle")

            Pagina.goto(f"{BaseUrl}/hardware")
            Pagina.wait_for_load_state("networkidle")

            Buscador = Pagina.locator('input[type="search"]')

            if Buscador.count() > 0:
                Buscador.first.fill(Etiqueta)

            Pagina.get_by_text(
                Etiqueta,
                exact=True
            ).wait_for(state="visible", timeout=15000)

        finally:
            Navegador.close()
