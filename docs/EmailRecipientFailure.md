# EmailRecipientFailure

A recipient that was not delivered.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** | The recipient&#39;s address. | 
**reason** | [**EmailFailureReason**](EmailFailureReason.md) |  | 
**error** | **str** | The explanation Elastic Email recorded, when there is one. | [optional] 

## Example

```python
from ElasticEmail.models.email_recipient_failure import EmailRecipientFailure

# TODO update the JSON string below
json = "{}"
# create an instance of EmailRecipientFailure from a JSON string
email_recipient_failure_instance = EmailRecipientFailure.from_json(json)
# print the JSON string representation of the object
print(EmailRecipientFailure.to_json())

# convert the object into a dict
email_recipient_failure_dict = email_recipient_failure_instance.to_dict()
# create an instance of EmailRecipientFailure from a dict
email_recipient_failure_from_dict = EmailRecipientFailure.from_dict(email_recipient_failure_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


