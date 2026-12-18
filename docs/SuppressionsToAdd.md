# SuppressionsToAdd

Addresses to suppress for one reason.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**emails** | **List[str]** | Email addresses to suppress. A request may contain at most 1,000. | 
**type** | [**SuppressionType**](SuppressionType.md) |  | 

## Example

```python
from ElasticEmail.models.suppressions_to_add import SuppressionsToAdd

# TODO update the JSON string below
json = "{}"
# create an instance of SuppressionsToAdd from a JSON string
suppressions_to_add_instance = SuppressionsToAdd.from_json(json)
# print the JSON string representation of the object
print(SuppressionsToAdd.to_json())

# convert the object into a dict
suppressions_to_add_dict = suppressions_to_add_instance.to_dict()
# create an instance of SuppressionsToAdd from a dict
suppressions_to_add_from_dict = SuppressionsToAdd.from_dict(suppressions_to_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


