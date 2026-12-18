# EmailTransactionRecipients

The addresses of a send's recipients, by what has happened to them.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pending** | **List[str]** | Recipients still waiting to be sent or retried. | 
**delivered** | **List[str]** | Recipients that were delivered. | 
**opened** | **List[str]** | Recipients that opened the email. | 
**clicked** | **List[str]** | Recipients that clicked a link. | 
**unsubscribed** | **List[str]** | Recipients that unsubscribed. | 
**abuse_reports** | **List[str]** | Recipients that reported the email as spam. | 

## Example

```python
from ElasticEmail.models.email_transaction_recipients import EmailTransactionRecipients

# TODO update the JSON string below
json = "{}"
# create an instance of EmailTransactionRecipients from a JSON string
email_transaction_recipients_instance = EmailTransactionRecipients.from_json(json)
# print the JSON string representation of the object
print(EmailTransactionRecipients.to_json())

# convert the object into a dict
email_transaction_recipients_dict = email_transaction_recipients_instance.to_dict()
# create an instance of EmailTransactionRecipients from a dict
email_transaction_recipients_from_dict = EmailTransactionRecipients.from_dict(email_transaction_recipients_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


