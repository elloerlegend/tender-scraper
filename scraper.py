from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time



def get_tenders(max_items=10):
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")

    path_to_driver = r"F:\chromedriver-win64\chromedriver-win64\chromedriver.exe"  # проверь свой путь
    service = Service(path_to_driver)

    driver = webdriver.Chrome(service=service, options=options)
    driver.get("https://www.b2b-center.ru/market/")

    try:
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".search-results__item"))
        )
    except:
        print("Элементы тендеров не найдены за время ожидания")
        driver.quit()
        return []

    tenders = []
    cards = driver.find_elements(By.CSS_SELECTOR, ".search-results__item")
    print(f"Найдено карточек: {len(cards)}")

    for card in cards[:max_items]:
        try:
            title_elem = card.find_element(By.CSS_SELECTOR, ".search-results-title")
            title = title_elem.text
            link = title_elem.get_attribute("href")

            desc = card.find_element(By.CSS_SELECTOR, ".search-results-title-desc").text
            buyer = card.find_element(By.CSS_SELECTOR, ".firm-info__name").text
            deadline = card.find_element(By.CSS_SELECTOR, ".date__finish").text

            tenders.append({
                "title": title,
                "link": link,
                "description": desc,
                "buyer": buyer,
                "deadline": deadline,
            })
        except Exception as e:
            print(f"Ошибка в карточке: {e}")
            continue

    driver.quit()
    return tenders

