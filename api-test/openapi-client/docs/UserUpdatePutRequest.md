# UserUpdatePutRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | [optional] 
**age** | **int** |  | [optional] 

## Example

```python
from openapi_client.models.user_update_put_request import UserUpdatePutRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UserUpdatePutRequest from a JSON string
user_update_put_request_instance = UserUpdatePutRequest.from_json(json)
# print the JSON string representation of the object
print(UserUpdatePutRequest.to_json())

# convert the object into a dict
user_update_put_request_dict = user_update_put_request_instance.to_dict()
# create an instance of UserUpdatePutRequest from a dict
user_update_put_request_from_dict = UserUpdatePutRequest.from_dict(user_update_put_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


