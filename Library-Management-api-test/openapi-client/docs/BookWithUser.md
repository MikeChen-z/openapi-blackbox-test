# BookWithUser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**isbn** | **str** |  | [optional] 
**book_name** | **str** |  | [optional] 
**nick_name** | **str** |  | [optional] 
**lendtime** | **datetime** |  | [optional] 
**deadtime** | **datetime** |  | [optional] 
**prolong** | **int** |  | [optional] 

## Example

```python
from openapi_client.models.book_with_user import BookWithUser

# TODO update the JSON string below
json = "{}"
# create an instance of BookWithUser from a JSON string
book_with_user_instance = BookWithUser.from_json(json)
# print the JSON string representation of the object
print(BookWithUser.to_json())

# convert the object into a dict
book_with_user_dict = book_with_user_instance.to_dict()
# create an instance of BookWithUser from a dict
book_with_user_from_dict = BookWithUser.from_dict(book_with_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


