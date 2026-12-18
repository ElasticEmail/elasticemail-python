# CreditChange

A change to a subaccount's email credit balance.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**credits** | **int** | The positive or negative number of credits to apply. | 
**notes** | **str** | An optional note recorded with the change. | [optional] 

## Example

```python
from ElasticEmail.models.credit_change import CreditChange

# TODO update the JSON string below
json = "{}"
# create an instance of CreditChange from a JSON string
credit_change_instance = CreditChange.from_json(json)
# print the JSON string representation of the object
print(CreditChange.to_json())

# convert the object into a dict
credit_change_dict = credit_change_instance.to_dict()
# create an instance of CreditChange from a dict
credit_change_from_dict = CreditChange.from_dict(credit_change_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


