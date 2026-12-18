# EmailMessage

One email that was sent, with its content and what happened to it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message_id** | **str** | The email&#39;s message id. | 
**transaction_id** | **str** | The send it belongs to. | 
**var_from** | **str** | The sender. | [optional] 
**envelope_from** | **str** | The envelope (return-path) sender. | [optional] 
**to** | **str** | The recipient. | 
**subject** | **str** | The subject line. | [optional] 
**body** | **str** | The body as HTML. | [optional] 
**status** | [**EmailMessageStatus**](EmailMessageStatus.md) |  | 
**status_changed_at** | **datetime** | When the status last changed. | 
**sent_at** | **datetime** | When the email was sent, once it has been. | [optional] 
**opened_at** | **datetime** | When the email was first opened, if it has been. | [optional] 
**clicked_at** | **datetime** | When a link in the email was first clicked, if one has been. | [optional] 
**error** | **str** | Why the email was not delivered, when it was not. | [optional] 
**attachments** | [**List[EmailMessageAttachment]**](EmailMessageAttachment.md) | The files the email carried. | 

## Example

```python
from ElasticEmail.models.email_message import EmailMessage

# TODO update the JSON string below
json = "{}"
# create an instance of EmailMessage from a JSON string
email_message_instance = EmailMessage.from_json(json)
# print the JSON string representation of the object
print(EmailMessage.to_json())

# convert the object into a dict
email_message_dict = email_message_instance.to_dict()
# create an instance of EmailMessage from a dict
email_message_from_dict = EmailMessage.from_dict(email_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


