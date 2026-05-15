# ResultObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** |  | [optional] 
**msg** | **str** |  | [optional] 
**data** | **object** |  | [optional] 

## Example

```python
from openapi_client.models.result_object import ResultObject

# TODO update the JSON string below
json = "{}"
# create an instance of ResultObject from a JSON string
result_object_instance = ResultObject.from_json(json)
# print the JSON string representation of the object
print(ResultObject.to_json())

# convert the object into a dict
result_object_dict = result_object_instance.to_dict()
# create an instance of ResultObject from a dict
result_object_from_dict = ResultObject.from_dict(result_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


