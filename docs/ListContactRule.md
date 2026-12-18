# ListContactRule

Contacts selected by a rule.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rule** | **str** | Rule that selects the contacts, with at least one complete condition, such as Status &#x3D; Active. Help with rules: https://help.elasticemail.com/en/articles/5162182-segment-rules | 

## Example

```python
from ElasticEmail.models.list_contact_rule import ListContactRule

# TODO update the JSON string below
json = "{}"
# create an instance of ListContactRule from a JSON string
list_contact_rule_instance = ListContactRule.from_json(json)
# print the JSON string representation of the object
print(ListContactRule.to_json())

# convert the object into a dict
list_contact_rule_dict = list_contact_rule_instance.to_dict()
# create an instance of ListContactRule from a dict
list_contact_rule_from_dict = ListContactRule.from_dict(list_contact_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


