# Abrir um navegador temporário
# from playwright.sync_api import sync_playwright
# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)  # Defina headless=False para abrir o navegador visível
#     context = browser.new_context()  # Cria um novo perfil temporário para páginas
#     page = browser.new_page()
#     page.goto("https://playground-devaprender.netlify.app/", wait_until="domcontentloaded") # domcontentloaded garante que o conteúdo da página seja carregado antes de prosseguir
#     input("Digite enter")
#     browser.close()  # O navegador será fechado ao sair do bloco with

    # Abrir um navegador persistente
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(
            user_data_dir=r'./automacao_whatsapp',
            headless=False,
            viewport={'width': 800, 'height': 600}, # resolução da tela
            accept_downloads=True, # Permite baixar arquivos automáticos
            downloads_path="downloads", # Define o caminho para salvar os arquivos baixados
            locale="pt-BR", # Define o idioma do navegador
        )
        browser.new_page().goto("https://web.whatsapp.com/", wait_until="domcontentloaded")
        input("Digite enter")
        browser.close()