from selenium import webdriver

from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC


def test_compra_e2e():

    options = webdriver.ChromeOptions()

    options.add_argument("--headless")

    options.add_argument("--no-sandbox")

    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)

    driver.get("http://localhost:5000")

    produto = driver.find_element(By.ID, "produto")

    produto.send_keys("1")

    botao = driver.find_element(By.ID, "comprar")

    botao.click()

    WebDriverWait(driver, 10).until(
        lambda d: d.find_element(By.ID, "mensagem").text != ""
    )

    mensagem = driver.find_element(By.ID, "mensagem")

    assert "Compra realizada com sucesso" in mensagem.text

    driver.quit()