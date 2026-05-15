# openapi_client.LendRecordController1Api

All URIs are relative to *http://localhost:8080*

Method | HTTP request | Description
------------- | ------------- | -------------
[**update2**](LendRecordController1Api.md#update2) | **PUT** /LendRecord1 | 


# **update2**
> ResultObject update2(lend_record)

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
    api_instance = openapi_client.LendRecordController1Api(api_client)
    lend_record = openapi_client.LendRecord() # LendRecord | 

    try:
        api_response = api_instance.update2(lend_record)
        print("The response of LendRecordController1Api->update2:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling LendRecordController1Api->update2: %s\n" % e)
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

