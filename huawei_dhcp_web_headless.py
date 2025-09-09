from playwright.sync_api import sync_playwright

MODEM_URL = "https://192.168.8.1"
USERNAME = "admin"
PASSWORD = "4tMDJjJHLQgN"

with sync_playwright() as p:
    # Avvia Chromium in modalità headless (senza interfaccia)
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    # Vai alla pagina di login
    page.goto(MODEM_URL)
    
    # Login (modifica i selettori se il firmware li cambia)
    page.fill('input[name="Username"]', USERNAME)
    page.fill('input[name="Password"]', PASSWORD)
    page.click('button[type="submit"]')
    
    # Attendere caricamento della pagina principale
    page.wait_for_timeout(3000)  # 3 secondi
    
    # Naviga alla sezione DHCP (modifica il selettore secondo il firmware)
    page.goto(f"{MODEM_URL}/html/lan.html")
    
    # Leggere lo stato DHCP
    dhcp_checkbox = page.query_selector('input[name="dhcpEnable"]')
    dhcp_status = dhcp_checkbox.is_checked() if dhcp_checkbox else None

    if dhcp_status is None:
        print("Impossibile leggere lo stato DHCP. Controlla i selettori.")
    else:
        print("DHCP attivo" if dhcp_status else "DHCP disabilitato")
        
        # Chiedere all'utente se disattivare
        choice = input("Vuoi disattivare il DHCP? (s/n): ")
        if choice.lower() == "s" and dhcp_status:
            dhcp_checkbox.click()  # toggle DHCP
            save_button = page.query_selector('button[name="save"]')
            if save_button:
                save_button.click()
                print("DHCP disattivato. Riavvia il modem per applicare le modifiche.")
            else:
                print("Pulsante salva non trovato. Modifica non applicata.")
        else:
            print("Uscita senza modifiche.")

    browser.close()
