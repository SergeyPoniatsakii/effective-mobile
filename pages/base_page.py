from selenium.webdriver.support import expected_conditions as EC
import allure
from selenium.webdriver.support.wait import WebDriverWait
from locators.main_page_locators import MainPageLocators

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Ожидание загрузки главной страницы')
    def wait_main_page(self):
        WebDriverWait(self.driver, 20).until(EC.visibility_of_element_located(MainPageLocators.your_career))

    @allure.step('Скролл до элемента')
    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script('arguments[0].scrollIntoView();', element)

    @allure.step('Ожидание загрузки элемента')
    def wait_load_element(self,locator):
        WebDriverWait(self.driver, 20).until(EC.visibility_of_element_located(locator))

    @allure.step('Кликнуть на элемент')
    def click_on_element(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step('Получить url страницы')
    def get_page_url(self):
        return self.driver.current_url

    @allure.step('Проверить отображение элемента')
    def element_is_displaying(self, locator):
        return self.driver.find_element(*locator).is_displayed()

    @allure.step('Переключиться на другое окно')
    def switch_to(self):
        WebDriverWait(self.driver, 10).until(EC.number_of_windows_to_be(2))
        all_windows = self.driver.window_handles
        for window in all_windows:
            if window != self.driver.current_window_handle:
                self.driver.switch_to.window(window)
                break