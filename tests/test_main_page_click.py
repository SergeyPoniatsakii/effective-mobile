import allure
from pages.main_page import MainPage

class TestFAQAnswers():

    @allure.title("Проверка переходов по клику блок Ваша карьера в IT начинается здесь")
    @allure.description("Тестирование перехода по клику на Оставить заявку")
    def test_request_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.request_btn_click()
        assert main_page.request_url_check() and main_page.request_display_check()

    @allure.title("Проверка переходов по клику блок Ваша карьера в IT начинается здесь")
    @allure.description("Тестирование перехода по клику на Узнать больше")
    def test_more_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.more_btn_click()
        assert main_page.more_url_check() and main_page.more_display_check()

    @allure.title("Проверка переходов по клику блок Ваша карьера в IT начинается здесь")
    @allure.description("Тестирование перехода по клику на Актуальные вакансии")
    def test_rel_vacancies_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.rel_vacancies_btn_click()
        main_page.switch_to()
        main_page.wait_junior_page_load()
        assert main_page.rel_vacancies_url_check() and main_page.rel_vacancies_display_check()


    @allure.title("Проверка переходов по клику блок Форматы сотрудничества")
    @allure.description("Тестирование перехода по клику на Аутстафф Выбрать формат")
    def test_out_sel_format_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.out_sel_format_btn_click()
        assert main_page.out_sel_format_url_check() and main_page.out_sel_format_display_check()

    @allure.title("Проверка переходов по клику блок Форматы сотрудничества")
    @allure.description("Тестирование перехода по клику на Помощь в трудоустройстве Выбрать формат")
    def test_emp_sel_format_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.emp_sel_format_btn_click()
        assert main_page.emp_sel_format_url_check() and main_page.emp_sel_format_display_check()

    @allure.title("Проверка переходов по клику блок Компания")
    @allure.description("Тестирование перехода по клику на О нас")
    def test_about_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.about_btn_click()
        assert main_page.about_url_check() and main_page.about_display_check()

    @allure.title("Проверка переходов по клику блок Компания")
    @allure.description("Тестирование перехода по клику на Вакансии")
    def test_vacancies_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.vacancies_btn_click()
        assert main_page.vacancies_url_check() and main_page.vacancies_display_check()

    @allure.title("Проверка переходов по клику блок Компания")
    @allure.description("Тестирование перехода по клику на Отзывы")
    def test_feedback_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.feedback_btn_click()
        assert main_page.feedback_url_check() and main_page.feedback_display_check()

    @allure.title("Проверка переходов по клику блок Компания")
    @allure.description("Тестирование перехода по клику на Контакты")
    def test_contact_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.contact_btn_click()
        assert main_page.contact_url_check() and main_page.contact_display_check()

    @allure.title("Проверка переходов по клику блок Услуги")
    @allure.description("Тестирование перехода по клику на Аутстафф")
    def test_outstaff_serv_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.outstaff_serv_btn_click()
        assert main_page.outstaff_serv_url_check() and main_page.outstaff_serv_display_check()

    @allure.title("Проверка переходов по клику блок Услуги")
    @allure.description("Тестирование перехода по клику на Трудоустройство")
    def test_employment_serv_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.employment_serv_btn_click()
        assert main_page.employment_serv_url_check() and main_page.employment_serv_display_check()

    @allure.title("Проверка переходов по клику блок Услуги")
    @allure.description("Тестирование перехода по клику на Консультация")
    def test_consultation_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.consultation_btn_click()
        assert main_page.consultation_url_check() and main_page.consultation_display_check()

    @allure.title("Проверка переходов по клику блок Футер")
    @allure.description("Тестирование перехода по клику на Политика конфиденциальности")
    def test_confidential_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.confidential_btn_click()
        assert main_page.confidential_url_check() and main_page.confidential_display_check()

    @allure.title("Проверка переходов по клику блок Футер")
    @allure.description("Тестирование перехода по клику на Условия использования")
    def test_conditions_btn_click(selfs, driver):
        main_page = MainPage(driver)
        main_page.use_conditions_btn_click()
        assert main_page.use_conditions_url_check() and main_page.use_conditions_display_check()