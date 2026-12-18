# ContactAdditions

What happened to each address when contacts were added.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contacts** | [**List[ContactAddition]**](ContactAddition.md) | One entry for each contact given, in the order given. | 

## Example

```python
from ElasticEmail.models.contact_additions import ContactAdditions

# TODO update the JSON string below
json = "{}"
# create an instance of ContactAdditions from a JSON string
contact_additions_instance = ContactAdditions.from_json(json)
# print the JSON string representation of the object
print(ContactAdditions.to_json())

# convert the object into a dict
contact_additions_dict = contact_additions_instance.to_dict()
# create an instance of ContactAdditions from a dict
contact_additions_from_dict = ContactAdditions.from_dict(contact_additions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


