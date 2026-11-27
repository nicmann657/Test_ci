import pytest
from selenium.webdriver.common.by import By
from conftest import *



@pytest.mark.usefixtures("conftest.runit")
class Testit:
    @pytest.mark.parametrize("user_name,password",[("standard_user","secret_sauce"),
                                                    ("locked_out_user","secret_sauce"),
                                                    ("problem_user","secret_sauce"),
                                                    ("performance_glitch_user","secret_sauce"),
                                                    ("error_user","secret_sauce"),
                                                    ("visual_user","secret_sauce")])
    def test_login(self,runit,user_name,password):
        driver = runit
       # assert "saucedemo" in runit.current_url
        driver.find_element(By.ID, "user-name").send_keys(user_name)
        driver.find_element(By.ID, "password").send_keys(password)

        assert driver.find_element(By.ID, "login-button").is_enabled()

        driver.find_element(By.ID, "login-button").click()
    @pytest.mark.parametrize("user_name,password",[("standard_user","secret_sauce")])
    @pytest.mark.slow
    def test_signUp(self, runit, user_name, password):
        driver = runit
        # assert "saucedemo" in runit.current_url
        driver.find_element(By.ID, "user-name").send_keys(user_name)
        driver.find_element(By.ID, "password").send_keys(password)

        assert driver.find_element(By.ID, "login-button").is_enabled()

        driver.find_element(By.ID, "login-button").click()





