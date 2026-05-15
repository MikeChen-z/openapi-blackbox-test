# UserAddPostRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**age** | **int** |  | [optional] 

## Example

```python
from openapi_client.models.user_add_post_request import UserAddPostRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UserAddPostRequest from a JSON string
user_add_post_request_instance = UserAddPostRequest.from_json(json)
# print the JSON string representation of the object
print(UserAddPostRequest.to_json())

# convert the object into a dict
user_add_post_request_dict = user_add_post_request_instance.to_dict()
# create an instance of UserAddPostRequest from a dict
user_add_post_request_from_dict = UserAddPostRequest.from_dict(user_add_post_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


