# ContactSelectionByEmails

Contacts selected by email address.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**emails** | **List[str]** | The contacts&#39; email addresses, at most 1,000. | 

## Example

```python
from ElasticEmail.models.contact_selection_by_emails import ContactSelectionByEmails

# TODO update the JSON string below
json = "{}"
# create an instance of ContactSelectionByEmails from a JSON string
contact_selection_by_emails_instance = ContactSelectionByEmails.from_json(json)
# print the JSON string representation of the object
print(ContactSelectionByEmails.to_json())

# convert the object into a dict
contact_selection_by_emails_dict = contact_selection_by_emails_instance.to_dict()
# create an instance of ContactSelectionByEmails from a dict
contact_selection_by_emails_from_dict = ContactSelectionByEmails.from_dict(contact_selection_by_emails_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


