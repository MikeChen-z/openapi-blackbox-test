# LendRecord


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**reader_id** | **int** |  | [optional] 
**isbn** | **str** |  | [optional] 
**bookname** | **str** |  | [optional] 
**lend_time** | **datetime** |  | [optional] 
**return_time** | **datetime** |  | [optional] 
**status** | **str** |  | [optional] 
**borrownum** | **int** |  | [optional] 

## Example

```python
from openapi_client.models.lend_record import LendRecord

# TODO update the JSON string below
json = "{}"
# create an instance of LendRecord from a JSON string
lend_record_instance = LendRecord.from_json(json)
# print the JSON string representation of the object
print(LendRecord.to_json())

# convert the object into a dict
lend_record_dict = lend_record_instance.to_dict()
# create an instance of LendRecord from a dict
lend_record_from_dict = LendRecord.from_dict(lend_record_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


