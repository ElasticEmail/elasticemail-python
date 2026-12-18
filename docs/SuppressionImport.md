# SuppressionImport

A file accepted for asynchronous suppression import.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | [**SuppressionType**](SuppressionType.md) |  | 
**file_name** | **str** | Name of the imported file. | 

## Example

```python
from ElasticEmail.models.suppression_import import SuppressionImport

# TODO update the JSON string below
json = "{}"
# create an instance of SuppressionImport from a JSON string
suppression_import_instance = SuppressionImport.from_json(json)
# print the JSON string representation of the object
print(SuppressionImport.to_json())

# convert the object into a dict
suppression_import_dict = suppression_import_instance.to_dict()
# create an instance of SuppressionImport from a dict
suppression_import_from_dict = SuppressionImport.from_dict(suppression_import_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


