# EmailSendResult

A send that was accepted. Whether it reached its recipients is known later: follow the status operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_id** | **str** | Identifies the send; read what happened to it with the status operation. | 
**message_id** | **str** | Identifies the email itself, when the send has exactly one recipient; absent otherwise. | [optional] 

## Example

```python
from ElasticEmail.models.email_send_result import EmailSendResult

# TODO update the JSON string below
json = "{}"
# create an instance of EmailSendResult from a JSON string
email_send_result_instance = EmailSendResult.from_json(json)
# print the JSON string representation of the object
print(EmailSendResult.to_json())

# convert the object into a dict
email_send_result_dict = email_send_result_instance.to_dict()
# create an instance of EmailSendResult from a dict
email_send_result_from_dict = EmailSendResult.from_dict(email_send_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


