# SuppressionsAdded

Recipients added to the suppression list.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[Suppression]**](Suppression.md) | Suppressions created or updated by the request. | 

## Example

```python
from ElasticEmail.models.suppressions_added import SuppressionsAdded

# TODO update the JSON string below
json = "{}"
# create an instance of SuppressionsAdded from a JSON string
suppressions_added_instance = SuppressionsAdded.from_json(json)
# print the JSON string representation of the object
print(SuppressionsAdded.to_json())

# convert the object into a dict
suppressions_added_dict = suppressions_added_instance.to_dict()
# create an instance of SuppressionsAdded from a dict
suppressions_added_from_dict = SuppressionsAdded.from_dict(suppressions_added_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


