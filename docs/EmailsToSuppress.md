# EmailsToSuppress

Addresses to suppress when the endpoint itself specifies the reason.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**emails** | **List[str]** | Email addresses to suppress. A request may contain at most 1,000. | 

## Example

```python
from ElasticEmail.models.emails_to_suppress import EmailsToSuppress

# TODO update the JSON string below
json = "{}"
# create an instance of EmailsToSuppress from a JSON string
emails_to_suppress_instance = EmailsToSuppress.from_json(json)
# print the JSON string representation of the object
print(EmailsToSuppress.to_json())

# convert the object into a dict
emails_to_suppress_dict = emails_to_suppress_instance.to_dict()
# create an instance of EmailsToSuppress from a dict
emails_to_suppress_from_dict = EmailsToSuppress.from_dict(emails_to_suppress_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


