import allure
from data.urls import Urls
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage

class MainPage(BasePage):

    @allure.step('Кликнуть Оставить заявку')
    def request_btn_click(self):
        self.wait_main_page()
        self.click_on_element(MainPageLocators.request_btn)

    @allure.step('Кликнуть Узнать больше')
    def more_btn_click(self):
        self.wait_main_page()
        self.click_on_element(MainPageLocators.more_btn)

    @allure.step('Кликнуть Актуальные вакансии')
    def rel_vacancies_btn_click(self):
        self.wait_main_page()
        self.click_on_element(MainPageLocators.rel_vacancies_btn)

    @allure.step('Кликнуть Аутстафф Выбрать формат')
    def out_sel_format_btn_click(self):
        self.wait_main_page()
        self.scroll_to_element(MainPageLocators.out_sel_format_btn)
        self.wait_load_element(MainPageLocators.out_sel_format_btn)
        self.click_on_element(MainPageLocators.out_sel_format_btn)

    @allure.step('Кликнуть Помощь в трудоустройстве Выбрать формат')
    def emp_sel_format_btn_click(self):
        self.wait_main_page()
        self.scroll_to_element(MainPageLocators.emp_sel_format_btn)
        self.wait_load_element(MainPageLocators.emp_sel_format_btn)
        self.click_on_element(MainPageLocators.emp_sel_format_btn)

    @allure.step('Кликнуть Компания О нас')
    def about_btn_click(self):
        self.wait_main_page()
        self.scroll_to_element(MainPageLocators.about_btn)
        self.wait_load_element(MainPageLocators.about_btn)
        self.click_on_element(MainPageLocators.about_btn)

    @allure.step('Кликнуть Компания Вакансии')
    def vacancies_btn_click(self):
        self.wait_main_page()
        self.scroll_to_element(MainPageLocators.vacancies_btn)
        self.wait_load_element(MainPageLocators.vacancies_btn)
        self.click_on_element(MainPageLocators.vacancies_btn)

    @allure.step('Кликнуть Компания Отзывы')
    def feedback_btn_click(self):
        self.wait_main_page()
        self.scroll_to_element(MainPageLocators.feedback_btn)
        self.wait_load_element(MainPageLocators.feedback_btn)
        self.click_on_element(MainPageLocators.feedback_btn)

    @allure.step('Кликнуть Компания Контакты')
    def contact_btn_click(self):
        self.wait_main_page()
        self.scroll_to_element(MainPageLocators.contact_btn)
        self.wait_load_element(MainPageLocators.contact_btn)
        self.click_on_element(MainPageLocators.contact_btn)

    @allure.step('Кликнуть Услуги Аутстафф')
    def outstaff_serv_btn_click(self):
        self.wait_main_page()
        self.scroll_to_element(MainPageLocators.outstaff_serv_btn)
        self.wait_load_element(MainPageLocators.outstaff_serv_btn)
        self.click_on_element(MainPageLocators.outstaff_serv_btn)

    @allure.step('Кликнуть Услуги Трудоустройство')
    def employment_serv_btn_click(self):
        self.wait_main_page()
        self.scroll_to_element(MainPageLocators.employment_serv_btn)
        self.wait_load_element(MainPageLocators.employment_serv_btn)
        self.click_on_element(MainPageLocators.employment_serv_btn)

    @allure.step('Кликнуть Услуги Консультации')
    def consultation_btn_click(self):
        self.wait_main_page()
        self.scroll_to_element(MainPageLocators.consultation_btn)
        self.wait_load_element(MainPageLocators.consultation_btn)
        self.click_on_element(MainPageLocators.consultation_btn)

    @allure.step('Кликнуть Политика конфиденциальности')
    def confidential_btn_click(self):
        self.wait_main_page()
        self.scroll_to_element(MainPageLocators.confidential_btn)
        self.wait_load_element(MainPageLocators.confidential_btn)
        self.click_on_element(MainPageLocators.confidential_btn)

    @allure.step('Кликнуть Условия использования')
    def use_conditions_btn_click(self):
        self.wait_main_page()
        self.scroll_to_element(MainPageLocators.use_conditions_btn)
        self.wait_load_element(MainPageLocators.use_conditions_btn)
        self.click_on_element(MainPageLocators.use_conditions_btn)

    @allure.step('Проверить url Оставить заявку')
    def request_url_check(self):
        return Urls.main_page_url in self.get_page_url()

    @allure.step('Проверить url Узнать больше')
    def more_url_check(self):
        return Urls.main_page_url in self.get_page_url()

    @allure.step('Проверить url Актуальные вакансии')
    def rel_vacancies_url_check(self):
        return Urls.vacancies_url in self.get_page_url()

    @allure.step('Проверить url Аутстафф Выбрать формат')
    def out_sel_format_url_check(self):
        return Urls.main_page_url in self.get_page_url()

    @allure.step('Проверить url Помощь в трудоустройстве Выбрать формат')
    def emp_sel_format_url_check(self):
        return Urls.main_page_url in self.get_page_url()

    @allure.step('Проверить url Компания О нас')
    def about_url_check(self):
        return Urls.about_url in self.get_page_url()

    @allure.step('Проверить url Компания Вакансии')
    def vacancies_url_check(self):
        return Urls.specializations_url in self.get_page_url()

    @allure.step('Проверить url Компания Отзывы')
    def feedback_url_check(self):
        return Urls.testimonials_url in self.get_page_url()

    @allure.step('Проверить url Компания Контакты')
    def contact_url_check(self):
        return Urls.confidentiality_url in self.get_page_url()

    @allure.step('Проверить url Услуги Аутстафф')
    def outstaff_serv_url_check(self):
        return Urls.services_url in self.get_page_url()

    @allure.step('Проверить url Услуги Трудоустройство')
    def employment_serv_url_check(self):
        return Urls.services_url in self.get_page_url()

    @allure.step('Проверить url Услуги Консультации')
    def consultation_url_check(self):
        return Urls.contact_url in self.get_page_url()

    @allure.step('Проверить url Политика конфиденциальности')
    def confidential_url_check(self):
        return Urls.confidentiality_url in self.get_page_url()

    @allure.step('Проверить url Условия использования')
    def use_conditions_url_check(self):
        return Urls.terms_use_url in self.get_page_url()

    @allure.step('Проверить переход Оставить заявку')
    def request_display_check(self):
        return self.element_is_displaying(MainPageLocators.contact_us)

    @allure.step('Проверить переход Узнать больше')
    def more_display_check(self):
        return self.element_is_displaying(MainPageLocators.cooperation)

    @allure.step('Проверить переход Актуальные вакансии')
    def rel_vacancies_display_check(self):
        return self.element_is_displaying(MainPageLocators.junior)

    @allure.step('Проверить переход Аутстафф Выбрать формат')
    def out_sel_format_display_check(self):
        return self.element_is_displaying(MainPageLocators.contact_us)

    @allure.step('Проверить переход Помощь в трудоустройстве Выбрать формат')
    def emp_sel_format_display_check(self):
        return self.element_is_displaying(MainPageLocators.contact_us)

    @allure.step('Проверить переход Компания О нас')
    def about_display_check(self):
        return self.element_is_displaying(MainPageLocators.about)

    @allure.step('Проверить переход Компания Вакансии')
    def vacancies_display_check(self):
        return self.element_is_displaying(MainPageLocators.vacancies)

    @allure.step('Проверить переход Компания Отзывы')
    def feedback_display_check(self):
        return self.element_is_displaying(MainPageLocators.feedback)

    @allure.step('Проверить переход Компания Контакты')
    def contact_display_check(self):
        return self.element_is_displaying(MainPageLocators.contact_us)

    @allure.step('Проверить переход Услуги Аутстафф')
    def outstaff_serv_display_check(self):
        return self.element_is_displaying(MainPageLocators.cooperation)

    @allure.step('Проверить переход Услуги Трудоустройство')
    def employment_serv_display_check(self):
        return self.element_is_displaying(MainPageLocators.cooperation)

    @allure.step('Проверить переход Услуги Консультации')
    def consultation_display_check(self):
        return self.element_is_displaying(MainPageLocators.contact_us)

    @allure.step('Проверить переход Политика конфиденциальности')
    def confidential_display_check(self):
        return self.element_is_displaying(MainPageLocators.your_career)

    @allure.step('Проверить переход Условия использования')
    def use_conditions_display_check(self):
        return self.element_is_displaying(MainPageLocators.your_career)

    @allure.step('Проверить переход Условия использования')
    def wait_junior_page_load(self):
        self.wait_load_element(MainPageLocators.junior)