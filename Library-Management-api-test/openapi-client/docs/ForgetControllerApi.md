# openapi_client.ForgetControllerApi

All URIs are relative to *http://localhost:8080*

Method | HTTP request | Description
------------- | ------------- | -------------
[**getcode1**](ForgetControllerApi.md#getcode1) | **GET** /forget/getcode | 
[**register1**](ForgetControllerApi.md#register1) | **POST** /forget/register | 


# **getcode1**
> ResultObject getcode1(username)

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
    api_instance = openapi_client.ForgetControllerApi(api_client)
    username = 'username_example' # str | 

    try:
        api_response = api_instance.getcode1(username)
        print("The response of ForgetControllerApi->getcode1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ForgetControllerApi->getcode1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **username** | **str**|  | 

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

# **register1**
> ResultObject register1(user)

### Example


```python
import openapi_client
from openapi_client.models.result_object import ResultObject
from openapi_client.models.user import User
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
    api_instance = openapi_client.ForgetControllerApi(api_client)
    user = openapi_client.User() # User | 

    try:
        api_response = api_instance.register1(user)
        print("The response of ForgetControllerApi->register1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ForgetControllerApi->register1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **user** | [**User**](User.md)|  | 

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

