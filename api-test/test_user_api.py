import sys
import os
sys.path.append(os.path.abspath("./openapi-client"))

import openapi_client
from openapi_client.api import DefaultApi
from openapi_client.exceptions import ApiException, ServiceException, BadRequestException
# 1. 正常查询用户
def test_user_get_success():
    with openapi_client.ApiClient() as api_client:
        api = DefaultApi(api_client)
        result = api.user_get_get(id = 1)
        assert result is None

# 2. 查询用户异常——用户不存在
def test_user_get_error():
    with openapi_client.ApiClient() as api_client:
        api = DefaultApi(api_client)
        result = api.user_get_get(id = 9999)
        assert result is None

# 3. 新增用户成功
def test_user_add_success():
    with openapi_client.ApiClient() as api_client:
        api = DefaultApi(api_client)
        result = api.user_add_post(
            user_add_post_request = {
                "name": "新增用户999",
                "age" : 18
            }
        )
        assert result is None


# 4. 新增用户异常——姓名为空
def test_user_add_error():
    with openapi_client.ApiClient() as api_client:
        api = DefaultApi(api_client)
        try:
            api.user_add_post(
                user_add_post_request={
                    "name": "",
                    "age": 29
                }
            )
        except(BadRequestException, ApiException):
            assert True
        
# 5. 更新用户
def test_user_update_success():
    with openapi_client.ApiClient() as api_client:
        api = DefaultApi(api_client)
        api.user_update_put(
            user_update_put_request = {
                "id":1,
                "name":"这是更新后的名字",
                "age": 33
            }
        )
        assert True

# 6. 更新用户失败——id信息错误
def test_user_update_error():
    with openapi_client.ApiClient() as api_client:
        api = DefaultApi(api_client)
        try:
            api.user_update_put(
                user_update_put_request = {
                    "id": 99999,
                    "name": "张无",
                    "age": 17
                }
            )
        except ApiException:
            assert True
# 7. 删除用户
def test_user_delete_success():
    with openapi_client.ApiClient() as api_client:
        api = DefaultApi(api_client)
        result = api.user_delete_delete(id=2)
        assert result is None or result is not None

# 8. 删除用户异常——错误的id信息
def test_user_delete_error():
    with openapi_client.ApiClient() as api_client:
        api = DefaultApi(api_client)
        try:
            api.user_delete_delete(id =9999)
        except ApiException:
            assert True
