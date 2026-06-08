from selenium import webdriver
from selenium.webdriver.common.by import By
from urllib.parse import quote_plus, urljoin
import time
import re
import requests
import pandas as pd


CIUDAD = "Madrid"
MAX_EMPRESAS_POR_BUSQUEDA = 20

BUSQUEDAS = [
    "consultora recursos humanos Madrid",
    "team building empresas Madrid",
    "consultora people and culture Madrid",
    "coworking Madrid"
]


def limpiar_email(email):
    return email.lower().strip().replace("mailto:", "")


def email_valido(email):
    basura = [
        ".png", ".jpg", ".jpeg", ".webp", ".gif",
        "example.com", "sentry", "wixpress", "wordpress",
        "schema.org", "email.com",
        "noreply@", "no-reply@",
        "admin@", "webmaster@"
    ]

    if any(x in email for x in basura):
        return False

    if len(email) > 80:
        return False

    return True


def es_email_personal(email):
    usuario = email.split("@")[0]
    return "." in usuario or "_" in usuario


def clasificar_email(email):
    if not email:
        return "sin_email"

    genericos = [
        "info@", "contacto@", "hello@", "hola@", "rrhh@",
        "talento@", "people@", "events@", "eventos@",
        "comercial@", "marketing@", "formacion@"
    ]

    if any(email.startswith(g) for g in genericos):
        return "corporativo_generico"

    if any(dominio in email for dominio in ["gmail.com", "hotmail.com", "yahoo.com", "outlook.com"]):
        return "email_no_corporativo"

    if es_email_personal(email):
        return "posible_email_personal_revisar"

    return "corporativo_posible"


def extraer_emails_de_web(web):
    if not web:
        return []

    rutas = [
        "",
        "/contacto",
        "/contact",
        "/contact-us",
        "/aviso-legal",
        "/legal",
        "/politica-de-privacidad",
        "/privacidad",
        "/privacy-policy"
    ]

    emails = set()
    headers = {"User-Agent": "Mozilla/5.0"}

    for ruta in rutas:
        url = urljoin(web, ruta)

        try:
            respuesta = requests.get(url, headers=headers, timeout=10)
            html = respuesta.text

            encontrados = re.findall(
                r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
                html
            )

            mailtos = re.findall(
                r"mailto:([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)",
                html
            )

            for email in encontrados + mailtos:
                email = limpiar_email(email)

                if email_valido(email):
                    emails.add(email)

        except Exception:
            pass

    return list(emails)


def hacer_scroll_resultados(driver, max_scrolls=25):
    try:
        panel = driver.find_element(By.XPATH, '//div[@role="feed"]')
        ultimo_total = 0

        for scroll in range(max_scrolls):
            driver.execute_script(
                "arguments[0].scrollTop = arguments[0].scrollHeight",
                panel
            )

            time.sleep(2)

            tarjetas = driver.find_elements(By.XPATH, '//div[contains(@class, "Nv2PK")]')
            total_actual = len(tarjetas)

            print(f"Scroll {scroll + 1}: {total_actual} tarjetas cargadas")

            if total_actual == ultimo_total:
                print("No cargaron más tarjetas. Paramos scroll.")
                break

            ultimo_total = total_actual

    except Exception as e:
        print(f"No se pudo hacer scroll: {e}")


def crear_fila(empresa, busqueda, web, telefono, direccion, email, tipo_email, fuente_email):
    return {
        "empresa": empresa,
        "busqueda_origen": busqueda,
        "ciudad": CIUDAD,
        "web": web,
        "telefono": telefono,
        "direccion": direccion,
        "email": email,
        "tipo_email": tipo_email,
        "fuente_email": fuente_email,
        "fecha_captura": pd.Timestamp.now().strftime("%Y-%m-%d"),
        "origen_dato": "Google Maps + web publica",
        "estado_uso_comercial": "pendiente_revision_humana",
        "nota_legal": "No enviar campanas masivas sin revision legal previa"
    }


def procesar_busqueda(driver, busqueda):
    datos = []

    url = f"https://www.google.com/maps/search/{quote_plus(busqueda)}?hl=es"
    driver.get(url)

    time.sleep(8)

    try:
        boton_aceptar = driver.find_element(
            By.XPATH,
            '//button[contains(., "Aceptar todo")]'
        )
        boton_aceptar.click()
        time.sleep(4)
    except Exception:
        pass

    print(f"\nBuscando: {busqueda}")

    hacer_scroll_resultados(driver, max_scrolls=25)

    tarjetas = driver.find_elements(
        By.XPATH,
        '//div[contains(@class, "Nv2PK")]'
    )

    print(f"Tarjetas reales encontradas: {len(tarjetas)}")

    urls_fichas = []

    for tarjeta in tarjetas:
        try:
            enlace = tarjeta.find_element(
                By.XPATH,
                './/a[contains(@href, "/maps/place/")]'
            )

            href = enlace.get_attribute("href")

            if href and href not in urls_fichas:
                urls_fichas.append(href)

        except Exception:
            pass

    print(f"Fichas únicas encontradas: {len(urls_fichas)}")

    print("\nPrimeras fichas encontradas:")
    for url_ficha in urls_fichas[:10]:
        print(url_ficha)

    urls_fichas = urls_fichas[:MAX_EMPRESAS_POR_BUSQUEDA]

    for index, url_ficha in enumerate(urls_fichas, start=1):
        try:
            driver.get(url_ficha)
            time.sleep(5)

            empresa = ""
            web = ""
            telefono = ""
            direccion = ""

            try:
                empresa = driver.find_element(By.XPATH, '//h1').text
            except Exception:
                pass

            try:
                web = driver.find_element(
                    By.XPATH,
                    '//a[contains(@aria-label, "Sitio web")]'
                ).get_attribute("href")
            except Exception:
                pass

            try:
                telefono = driver.find_element(
                    By.XPATH,
                    '//button[contains(@aria-label, "Teléfono")]'
                ).get_attribute("aria-label")

                telefono = telefono.replace("Teléfono:", "").strip()
            except Exception:
                pass

            try:
                direccion = driver.find_element(
                    By.XPATH,
                    '//button[contains(@aria-label, "Dirección")]'
                ).get_attribute("aria-label")

                direccion = direccion.replace("Dirección:", "").strip()
            except Exception:
                pass

            print(f"Procesando {index}/{len(urls_fichas)}: {empresa} | {web}")

            emails = extraer_emails_de_web(web)

            if emails:
                for email in emails:
                    datos.append(
                        crear_fila(
                            empresa=empresa,
                            busqueda=busqueda,
                            web=web,
                            telefono=telefono,
                            direccion=direccion,
                            email=email,
                            tipo_email=clasificar_email(email),
                            fuente_email=web
                        )
                    )
            else:
                datos.append(
                    crear_fila(
                        empresa=empresa,
                        busqueda=busqueda,
                        web=web,
                        telefono=telefono,
                        direccion=direccion,
                        email="",
                        tipo_email="sin_email_encontrado",
                        fuente_email=""
                    )
                )

        except Exception as e:
            print(f"Error procesando ficha {index}: {e}")

    return datos

def main():
    driver = webdriver.Chrome()
    todos_los_datos = []

    for busqueda in BUSQUEDAS:
        datos_busqueda = procesar_busqueda(driver, busqueda)
        todos_los_datos.extend(datos_busqueda)

    driver.quit()

    df = pd.DataFrame(todos_los_datos)

    if not df.empty:
        df = df.drop_duplicates(subset=["empresa", "web", "email"])

    df.to_excel("leads_escape_boxes_madrid.xlsx", index=False)
    df.to_csv("leads_escape_boxes_madrid.csv", index=False, encoding="utf-8-sig")

    print("\nProceso terminado")
    print(f"Total filas: {len(df)}")
    print("Archivo generado: leads_escape_boxes_madrid.xlsx")
    print("Archivo generado: leads_escape_boxes_madrid.csv")


if __name__ == "__main__":
    main()