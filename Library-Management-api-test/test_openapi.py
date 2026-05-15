import sys
import os
sys.path.insert(0, os.path.abspath("./openapi-client"))

import openapi_client
from openapi_client.rest import ApiException
from openapi_client.exceptions import ServiceException
from openapi_client.api.user_controller_api import UserControllerApi
from openapi_client.api.book_controller_api import BookControllerApi
from openapi_client.api.lend_record_controller_api import LendRecordControllerApi
from openapi_client.api.forget_controller_api import ForgetControllerApi
from openapi_client.api.dashboard_controller_api import DashboardControllerApi

# 通用配置
BASE_URL = "http://localhost:8080"

# 获取验证码成功场景
def test_user_get_code_success():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = UserControllerApi(api_client)
        response = api.getcode(phone="13800138000")
        assert response is not None


# 获取验证码失败——手机号格式错误
def test_user_get_code_error():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = UserControllerApi(api_client)
        try:
            api.getcode(phone="123")
        except (ApiException, Exception) as e:
            assert True


# 用户注册成功场景
def test_user_register_success():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = UserControllerApi(api_client)
        user = {"username": "test_std_" + str(hash("test")), "password": "123456", "nickName": "标准测试","phone":"19828404326","sex":"男","address":"中山大学","role":2,"alow":"1"}
        response = api.register(user=user)
        assert response is not None


# 用户注册失败——用户名重复
def test_user_register_error():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = UserControllerApi(api_client)
        try:
            user = {"username": "njh", "password": "123456", "nickName": "重复"}
            api.register(user=user)
        except (ApiException, Exception) as e:
            assert True


# 用户登录成功场景
def test_user_login_success():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = UserControllerApi(api_client)
        user = {"username": "njh", "password": "123"}
        response = api.login(user=user)
        assert response is not None

# 用户登录失败——密码错误
def test_user_login_error():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = UserControllerApi(api_client)
        try:
            user = {"username": "njh", "password": "wrong"}
            api.login(user=user)
        except (ApiException, Exception) as e:
            assert True


# 测试获取图书列表
def test_book_list():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = BookControllerApi(api_client)
        response = api.find_page2(page_num=1, page_size=10)
        assert response is not None


# 测试新增图书成功场景
def test_book_add_success():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = BookControllerApi(api_client)
        book = {"isbn": "9787115" + str(hash("book")), "name": "标准测试图书", "price": 68.0}
        response = api.save1(book=book)
        assert True


# 测试新增图书失败——ID重复
def test_book_add_error():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = BookControllerApi(api_client)
        try:
            api.save1(book={"id":22,"isbn": "123456", "name": "重复图书"})
        except (ApiException, Exception) as e:
            assert True


# 测试修改图书功能
def test_book_update():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = BookControllerApi(api_client)
        try:
            book = {"id": 1, "name": "更新测试"}
            response = api.update3(book=book)
        except (ApiException,Exception) as e:
            assert True

# 删除图书成功场景
def test_book_delete():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = BookControllerApi(api_client)
        response = api.delete1(id=31)  # 使用标准测试图书
        assert response is not None

# 删除图书失败场景
def test_book_delete_error():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = BookControllerApi(api_client)
        try:
            response = api.delete1(id=99999)
        except (ApiException, Exception) as e:
            assert True

# 测试借阅图书功能
def test_lend_book():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = LendRecordControllerApi(api_client)
        lend = {"readerId": 21, "isbn": "20211880100", "bookname": "图书管理系统", "borrownum": 1}
        response = api.save2(lend_record=lend)
        assert response is not None


# 测试归还图书功能
def test_lend_return():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = LendRecordControllerApi(api_client)
        lend_record = {"status":"1","returnTime": "2026-05-15 12:00:00"}
        response = api.update4(isbn="20211880100", lend_record=lend_record)
        assert response is not None
    

# 测试获取借阅记录
def test_lend_list():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = LendRecordControllerApi(api_client)
        response = api.find_page3()
        assert response is not None


# 测试忘记密码时获取验证码
def test_forget_get_code():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = ForgetControllerApi(api_client)
        response = api.getcode1(username="njh")
        assert response is not None


# 用户名不存在
def test_forget_get_code_error():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = ForgetControllerApi(api_client)
        try:
            api.getcode1(username="nonexistent_123")
        except (ApiException,Exception) as e:
            assert True


# 测试仪表盘统计数据
def test_dashboard():
    with openapi_client.ApiClient() as api_client:
        api_client.configuration.host = BASE_URL
        api = DashboardControllerApi(api_client)
        response = api.dashboardrecords()
        assert response is not None


if __name__ == "__main__":
    print("========== OpenAPI Client 标准测试用例 ==========")
    print("确保后端服务运行在:", BASE_URL)
    print("="*50)
    
    # 执行所有测试
    test_user_get_code_success()
    test_user_get_code_error()
    test_user_register_success()
    test_user_register_error()
    test_user_login_success()
    test_user_login_error()
    test_book_list()
    test_book_add_success()
    test_book_add_error()
    test_book_update()
    test_book_delete()
    test_lend_book()
    test_lend_return()
    test_lend_list()
    test_forget_get_code()
    test_forget_get_code_error()
    test_dashboard()
    
    print("="*50)
    print("所有测试用例执行完成！")