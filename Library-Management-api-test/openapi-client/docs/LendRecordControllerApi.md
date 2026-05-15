# openapi_client.LendRecordControllerApi

All URIs are relative to *http://localhost:8080*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete2**](LendRecordControllerApi.md#delete2) | **DELETE** /LendRecord/{isbn} | 
[**delete_record1**](LendRecordControllerApi.md#delete_record1) | **POST** /LendRecord/deleteRecord | 
[**delete_records1**](LendRecordControllerApi.md#delete_records1) | **POST** /LendRecord/deleteRecords | 
[**find_page3**](LendRecordControllerApi.md#find_page3) | **GET** /LendRecord | 
[**save2**](LendRecordControllerApi.md#save2) | **POST** /LendRecord | 
[**update21**](LendRecordControllerApi.md#update21) | **PUT** /LendRecord/{lendTime} | 
[**update4**](LendRecordControllerApi.md#update4) | **PUT** /LendRecord/{isbn} | 


# **delete2**
> ResultObject delete2(isbn)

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
    api_instance = openapi_client.LendRecordControllerApi(api_client)
    isbn = 'isbn_example' # str | 

    try:
        api_response = api_instance.delete2(isbn)
        print("The response of LendRecordControllerApi->delete2:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LendRecordControllerApi->delete2: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **isbn** | **str**|  | 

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

# **delete_record1**
> ResultObject delete_record1(lend_record)

### Example


```python
import openapi_client
from openapi_client.models.lend_record import LendRecord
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
    api_instance = openapi_client.LendRecordControllerApi(api_client)
    lend_record = openapi_client.LendRecord() # LendRecord | 

    try:
        api_response = api_instance.delete_record1(lend_record)
        print("The response of LendRecordControllerApi->delete_record1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LendRecordControllerApi->delete_record1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **lend_record** | [**LendRecord**](LendRecord.md)|  | 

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

# **delete_records1**
> ResultObject delete_records1(lend_record)

### Example


```python
import openapi_client
from openapi_client.models.lend_record import LendRecord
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
    api_instance = openapi_client.LendRecordControllerApi(api_client)
    lend_record = [openapi_client.LendRecord()] # List[LendRecord] | 

    try:
        api_response = api_instance.delete_records1(lend_record)
        print("The response of LendRecordControllerApi->delete_records1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LendRecordControllerApi->delete_records1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **lend_record** | [**List[LendRecord]**](LendRecord.md)|  | 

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

# **find_page3**
> ResultObject find_page3(page_num=page_num, page_size=page_size, search1=search1, search2=search2, search3=search3)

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
    api_instance = openapi_client.LendRecordControllerApi(api_client)
    page_num = 1 # int |  (optional) (default to 1)
    page_size = 10 # int |  (optional) (default to 10)
    search1 = '' # str |  (optional) (default to '')
    search2 = '' # str |  (optional) (default to '')
    search3 = '' # str |  (optional) (default to '')

    try:
        api_response = api_instance.find_page3(page_num=page_num, page_size=page_size, search1=search1, search2=search2, search3=search3)
        print("The response of LendRecordControllerApi->find_page3:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LendRecordControllerApi->find_page3: %s\n" % e)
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

# **save2**
> ResultObject save2(lend_record)

### Example


```python
import openapi_client
from openapi_client.models.lend_record import LendRecord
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
    api_instance = openapi_client.LendRecordControllerApi(api_client)
    lend_record = openapi_client.LendRecord() # LendRecord | 

    try:
        api_response = api_instance.save2(lend_record)
        print("The response of LendRecordControllerApi->save2:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LendRecordControllerApi->save2: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **lend_record** | [**LendRecord**](LendRecord.md)|  | 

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

# **update21**
> ResultObject update21(lend_time, lend_record)

### Example


```python
import openapi_client
from openapi_client.models.lend_record import LendRecord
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
    api_instance = openapi_client.LendRecordControllerApi(api_client)
    lend_time = '2013-10-20T19:20:30+01:00' # datetime | 
    lend_record = openapi_client.LendRecord() # LendRecord | 

    try:
        api_response = api_instance.update21(lend_time, lend_record)
        print("The response of LendRecordControllerApi->update21:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LendRecordControllerApi->update21: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **lend_time** | **datetime**|  | 
 **lend_record** | [**LendRecord**](LendRecord.md)|  | 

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

# **update4**
> ResultObject update4(isbn, lend_record)

### Example


```python
import openapi_client
from openapi_client.models.lend_record import LendRecord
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
    api_instance = openapi_client.LendRecordControllerApi(api_client)
    isbn = 'isbn_example' # str | 
    lend_record = openapi_client.LendRecord() # LendRecord | 

    try:
        api_response = api_instance.update4(isbn, lend_record)
        print("The response of LendRecordControllerApi->update4:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LendRecordControllerApi->update4: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **isbn** | **str**|  | 
 **lend_record** | [**LendRecord**](LendRecord.md)|  | 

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

