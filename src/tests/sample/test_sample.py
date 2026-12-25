import pytest
import allure

@allure.title("verify passed that the framework is working")
def test_sample_pass():
    assert True==True

@allure.title("verify failed that the framework is working")
def test_sample_fail():
    assert False==True


#in terminal: pytest src/tests/sample/test_sample.py --alluredir=allure_results -s

# you can also use below command for running by file directory :
# pytest "C:\Users\Asus\PycharmProjects\PythonProject\project1testacademy\src\tests\sample\test_sample.py" --alluredir=allure_results -s
#for generating an HTML report: allure serve allure_results
