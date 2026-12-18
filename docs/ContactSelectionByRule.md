# ContactSelectionByRule

Contacts selected by a rule.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rule** | **str** | The rule that selects the contacts, with at least one complete condition (a field, an operator and a value), such as Status &#x3D; Active. | 

## Example

```python
from ElasticEmail.models.contact_selection_by_rule import ContactSelectionByRule

# TODO update the JSON string below
json = "{}"
# create an instance of ContactSelectionByRule from a JSON string
contact_selection_by_rule_instance = ContactSelectionByRule.from_json(json)
# print the JSON string representation of the object
print(ContactSelectionByRule.to_json())

# convert the object into a dict
contact_selection_by_rule_dict = contact_selection_by_rule_instance.to_dict()
# create an instance of ContactSelectionByRule from a dict
contact_selection_by_rule_from_dict = ContactSelectionByRule.from_dict(contact_selection_by_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


