# ListContactEmails

Contacts selected by address.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**emails** | **List[str]** | Addresses of the contacts, at least one and at most 1,000. Addresses that differ only in letter case count as one. | 

## Example

```python
from ElasticEmail.models.list_contact_emails import ListContactEmails

# TODO update the JSON string below
json = "{}"
# create an instance of ListContactEmails from a JSON string
list_contact_emails_instance = ListContactEmails.from_json(json)
# print the JSON string representation of the object
print(ListContactEmails.to_json())

# convert the object into a dict
list_contact_emails_dict = list_contact_emails_instance.to_dict()
# create an instance of ListContactEmails from a dict
list_contact_emails_from_dict = ListContactEmails.from_dict(list_contact_emails_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


