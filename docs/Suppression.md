# Suppression

A suppressed recipient and the reason it cannot receive email.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | Suppressed email address. | 
**type** | [**SuppressionType**](SuppressionType.md) |  | 
**friendly_error_message** | **str** | Explanation recorded when the address was suppressed, when available. | [optional] 
**error_code** | **int** | SMTP error code that caused a bounce, when available. | [optional] 
**date_updated** | **datetime** | When the suppression was last changed. | [optional] 

## Example

```python
from ElasticEmail.models.suppression import Suppression

# TODO update the JSON string below
json = "{}"
# create an instance of Suppression from a JSON string
suppression_instance = Suppression.from_json(json)
# print the JSON string representation of the object
print(Suppression.to_json())

# convert the object into a dict
suppression_dict = suppression_instance.to_dict()
# create an instance of Suppression from a dict
suppression_from_dict = Suppression.from_dict(suppression_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


