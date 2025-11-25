from bs4 import BeautifulSoup
import pytest
import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities

class TestExtracaoconteudo():
  def setup_method(self, method):
    self.driver = webdriver.Firefox()
    self.vars = {}
  
  def teardown_method(self, method):
    self.driver.quit()
  
  def test_extracaoconteudo(self):
    self.driver.get("https://www.selenium.dev/pt-br/documentation/")
    self.driver.set_window_size(968, 877)
    wait = WebDriverWait(self.driver, 10)

    wait.until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, "nav.toc-sidebar")))
    menu = self.driver.find_element(By.CSS_SELECTOR, "nav.toc-sidebar")
    itens = menu.find_elements(By.CSS_SELECTOR, "li > a[href^='/pt-br']")

    itens[0].click()

    wait.until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, "article")))
    elemento = self.driver.find_element(By.CSS_SELECTOR, "article")

    actions = ActionChains(self.driver)
    actions.move_to_element(elemento).click().perform()
    actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
    actions.key_down(Keys.CONTROL).send_keys('c').key_up(Keys.CONTROL).perform()

    self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)
    pagina = self.driver.page_source

    with open("conteudo_selenium.html", "w", encoding="utf-8") as arquivo:
      arquivo.write(pagina)

    soup = BeautifulSoup(pagina, "html.parser")
    print(soup.prettify())
