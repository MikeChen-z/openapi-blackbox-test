# openapi_client.BookWithUserControllerApi

All URIs are relative to *http://localhost:8080*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_record**](BookWithUserControllerApi.md#delete_record) | **POST** /bookwithuser/deleteRecord | 
[**delete_records**](BookWithUserControllerApi.md#delete_records) | **POST** /bookwithuser/deleteRecords | 
[**find_page1**](BookWithUserControllerApi.md#find_page1) | **GET** /bookwithuser | 
[**insert_new**](BookWithUserControllerApi.md#insert_new) | **POST** /bookwithuser/insertNew | 
[**update5**](BookWithUserControllerApi.md#update5) | **POST** /bookwithuser | 


# **delete_record**
> ResultObject delete_record(book_with_user)

### Example


```python
import openapi_client
from openapi_client.models.book_with_user import BookWithUser
from openapi_client.models.result_object import ResultObject
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost:8080
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost:8080"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.BookWithUserControllerApi(api_client)
    book_with_user = openapi_client.BookWithUser() # BookWithUser | 

    try:
        api_response = api_instance.delete_record(book_with_user)
        print("The response of BookWithUserControllerApi->delete_record:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookWithUserControllerApi->delete_record: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **book_with_user** | [**BookWithUser**](BookWithUser.md)|  | 

### Return type

[**ResultObject**](ResultObject.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: */*

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_records**
> ResultObject delete_records(book_with_user)

### Example


```python
import openapi_client
from openapi_client.models.book_with_user import BookWithUser
from openapi_client.models.result_object import ResultObject
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost:8080
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost:8080"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.BookWithUserControllerApi(api_client)
    book_with_user = [openapi_client.BookWithUser()] # List[BookWithUser] | 

    try:
        api_response = api_instance.delete_records(book_with_user)
        print("The response of BookWithUserControllerApi->delete_records:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookWithUserControllerApi->delete_records: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **book_with_user** | [**List[BookWithUser]**](BookWithUser.md)|  | 

### Return type

[**ResultObject**](ResultObject.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: */*

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **find_page1**
> ResultObject find_page1(page_num=page_num, page_size=page_size, search1=search1, search2=search2, search3=search3)

### Example


```python
import openapi_client
from openapi_client.models.result_object import ResultObject
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost:8080
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost:8080"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.BookWithUserControllerApi(api_client)
    page_num = 1 # int |  (optional) (default to 1)
    page_size = 10 # int |  (optional) (default to 10)
    search1 = '' # str |  (optional) (default to '')
    search2 = '' # str |  (optional) (default to '')
    search3 = '' # str |  (optional) (default to '')

    try:
        api_response = api_instance.find_page1(page_num=page_num, page_size=page_size, search1=search1, search2=search2, search3=search3)
        print("The response of BookWithUserControllerApi->find_page1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookWithUserControllerApi->find_page1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_num** | **int**|  | [optional] [default to 1]
 **page_size** | **int**|  | [optional] [default to 10]
 **search1** | **str**|  | [optional] [default to &#39;&#39;]
 **search2** | **str**|  | [optional] [default to &#39;&#39;]
 **search3** | **str**|  | [optional] [default to &#39;&#39;]

### Return type

[**ResultObject**](ResultObject.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: */*

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **insert_new**
> ResultObject insert_new(book_with_user)

### Example


```python
import openapi_client
from openapi_client.models.book_with_user import BookWithUser
from openapi_client.models.result_object import ResultObject
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost:8080
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost:8080"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.BookWithUserControllerApi(api_client)
    book_with_user = openapi_client.BookWithUser() # BookWithUser | 

    try:
        api_response = api_instance.insert_new(book_with_user)
        print("The response of BookWithUserControllerApi->insert_new:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookWithUserControllerApi->insert_new: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **book_with_user** | [**BookWithUser**](BookWithUser.md)|  | 

### Return type

[**ResultObject**](ResultObject.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: */*

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update5**
> ResultObject update5(book_with_user)

### Example


```python
import openapi_client
from openapi_client.models.book_with_user import BookWithUser
from openapi_client.models.result_object import ResultObject
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost:8080
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost:8080"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.BookWithUserControllerApi(api_client)
    book_with_user = openapi_client.BookWithUser() # BookWithUser | 

    try:
        api_response = api_instance.update5(book_with_user)
        print("The response of BookWithUserControllerApi->update5:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookWithUserControllerApi->update5: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **book_with_user** | [**BookWithUser**](BookWithUser.md)|  | 

### Return type

[**ResultObject**](ResultObject.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: */*

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

