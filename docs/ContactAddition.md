# ContactAddition

What happened to one address when contacts were added, and the contact as stored afterwards.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The email address, as stored. | 
**outcome** | [**ContactAddOutcome**](ContactAddOutcome.md) |  | 
**contact** | [**ContactDetails**](ContactDetails.md) |  | 

## Example

```python
from ElasticEmail.models.contact_addition import ContactAddition

# TODO update the JSON string below
json = "{}"
# create an instance of ContactAddition from a JSON string
contact_addition_instance = ContactAddition.from_json(json)
# print the JSON string representation of the object
print(ContactAddition.to_json())

# convert the object into a dict
contact_addition_dict = contact_addition_instance.to_dict()
# create an instance of ContactAddition from a dict
contact_addition_from_dict = ContactAddition.from_dict(contact_addition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


