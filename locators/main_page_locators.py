from selenium.webdriver.common.by import By

class MainPageLocators:

    # Ваша карьера в IT
    your_career = (By.XPATH, "//div[@class='relative z-10 max-w-6xl mx-auto px-4 py-20 text-center']")

    # Кнопка Отставить заявку
    request_btn = (By.XPATH, "//button[text()='Оставить заявку']")

    # Кнопка Узнать больше
    more_btn = (By.XPATH, "//button[text()='Узнать больше']")

    # Кнопка Актуальные вакансии
    rel_vacancies_btn = (By.XPATH, "//a[@href='https://ai-hunt.ru/vacancies/']")

    # Кнопка Аутстафф Выбрать формат
    out_sel_format_btn = (By.XPATH, "(//button[contains(text(), 'Выбрать формат')])[1]")

    # Кнопка Помощь в трудоустройстве Выбрать формат
    emp_sel_format_btn = (By.XPATH, "(//button[contains(text(), 'Выбрать формат')])[2]")

    # Кнопка Компания О нас
    about_btn = (By.XPATH, "//a[@href='#about']")

    # Кнопка Компания Вакансии
    vacancies_btn = (By.XPATH, "//a[@href='#specializations']")

    # Кнопка Компания Отзывы
    feedback_btn = (By.XPATH, "//a[@href='#testimonials']")

    # Кнопка Компания Контакты
    contact_btn = (By.XPATH, "//a[@href='#contact' and text()='Контакты']")

    # Кнопка Услуги Аутстафф
    outstaff_serv_btn = (By.XPATH, "//a[@href='#services' and text()='Аутстафф']")

    # Кнопка Услуги Трудоустройство
    employment_serv_btn = (By.XPATH, "//a[@href='#services' and text()='Трудоустройство']")

    # Кнопка Услуги Консультация
    consultation_btn = (By.XPATH, "//a[@href='#contact' and text()='Консультация']")

    # Кнопка Политика конфиденциальности
    confidential_btn = (By.XPATH, "//a[@href='#' and text()='Политика конфиденциальности']")

    # Кнопка Условия использования
    use_conditions_btn = (By.XPATH, "//a[@href='#' and text()='Условия использования']")

    # Блок Свяжитесь с нами
    contact_us = (By.XPATH, "//div[@class='max-w-4xl mx-auto px-4 relative z-10']")

    # Блок Форматы сотрудничества
    cooperation = (By.XPATH, "//section[@id='services']")

    # Наши Junior вакансии
    junior = (By.XPATH, "//h1[text()='Наши Junior вакансии']")

    # Наши Отзывы специалистов
    feedback = (By.XPATH, "//h2[@class='mb-6 text-text-primary text-4xl md:text-5xl' and text()='Отзывы специалистов']")

    # Наши О компании
    about = (By.XPATH, "//h2[@class='mb-6 text-text-primary text-4xl md:text-5xl' and text()='О компании']")

    # Наши Кого мы ищем
    vacancies = (By.XPATH, "//h2[@class='mb-6 text-text-primary text-4xl md:text-5xl' and text()='Кого мы ищем']")