from selenium.webdriver.common.by import By


class OrderFeedPageLocators:
    TOTAL_ALL = (By.XPATH, "//p[contains(text(), 'Выполнено за все время') or contains(text(), 'всё время')]/following-sibling::p")
    TOTAL_TODAY = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня')]/following-sibling::p")
    IN_PROGRESS_SECTION = (By.XPATH, "//p[contains(text(), 'В работе')]/following-sibling::ul | //ul[contains(@class, 'OrderFeed')]")
    ORDER_NUMBERS = (By.XPATH, "//ul[contains(@class, 'OrderFeed') or contains(@class, 'orderList')]//p[contains(@class, 'digits') or contains(@class, 'number') or contains(text(), '#')]")
    FEED_LINK_ACTIVE = (By.XPATH, "//a[contains(@href, '/feed') or contains(@class, 'active')]")
