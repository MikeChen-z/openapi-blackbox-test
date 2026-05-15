# openapi_client.BookControllerApi

All URIs are relative to *http://localhost:8080*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete1**](BookControllerApi.md#delete1) | **DELETE** /book/{id} | 
[**delete_batch1**](BookControllerApi.md#delete_batch1) | **POST** /book/deleteBatch | 
[**find_page2**](BookControllerApi.md#find_page2) | **GET** /book | 
[**save1**](BookControllerApi.md#save1) | **POST** /book | 
[**update3**](BookControllerApi.md#update3) | **PUT** /book | 


# **delete1**
> ResultObject delete1(id)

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
    api_instance = openapi_client.BookControllerApi(api_client)
    id = 56 # int | 

    try:
        api_response = api_instance.delete1(id)
        print("The response of BookControllerApi->delete1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookControllerApi->delete1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 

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

# **delete_batch1**
> ResultObject delete_batch1(request_body)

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
    api_instance = openapi_client.BookControllerApi(api_client)
    request_body = [56] # List[int] | 

    try:
        api_response = api_instance.delete_batch1(request_body)
        print("The response of BookControllerApi->delete_batch1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookControllerApi->delete_batch1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_body** | [**List[int]**](int.md)|  | 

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

# **find_page2**
> ResultObject find_page2(page_num=page_num, page_size=page_size, search1=search1, search2=search2, search3=search3)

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
    api_instance = openapi_client.BookControllerApi(api_client)
    page_num = 1 # int |  (optional) (default to 1)
    page_size = 10 # int |  (optional) (default to 10)
    search1 = '' # str |  (optional) (default to '')
    search2 = '' # str |  (optional) (default to '')
    search3 = '' # str |  (optional) (default to '')

    try:
        api_response = api_instance.find_page2(page_num=page_num, page_size=page_size, search1=search1, search2=search2, search3=search3)
        print("The response of BookControllerApi->find_page2:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookControllerApi->find_page2: %s\n" % e)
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

# **save1**
> ResultObject save1(book)

### Example


```python
import openapi_client
from openapi_client.models.book import Book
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
    api_instance = openapi_client.BookControllerApi(api_client)
    book = openapi_client.Book() # Book | 

    try:
        api_response = api_instance.save1(book)
        print("The response of BookControllerApi->save1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookControllerApi->save1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **book** | [**Book**](Book.md)|  | 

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

# **update3**
> ResultObject update3(book)

### Example


```python
import openapi_client
from openapi_client.models.book import Book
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
    api_instance = openapi_client.BookControllerApi(api_client)
    book = openapi_client.Book() # Book | 

    try:
        api_response = api_instance.update3(book)
        print("The response of BookControllerApi->update3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BookControllerApi->update3: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **book** | [**Book**](Book.md)|  | 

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

