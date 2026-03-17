from playwright.sync_api import sync_playwright

# Abrir um navegador temporário
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # Defina headless=False para abrir o navegador visível
    context = browser.new_context()  # Cria um novo perfil temporário para páginas
    page = browser.new_page()
    page.goto("https://playground-devaprender.netlify.app/", wait_until="domcontentloaded") # domcontentloaded garante que o conteúdo da página seja carregado antes de prosseguir
    input("Digite enter")
    browser.close()  # O navegador será fechado ao sair do bloco with

    
    # Abrir um navegador persistente
