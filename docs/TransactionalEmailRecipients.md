# TransactionalEmailRecipients

The recipients of a transactional email. To, CC and BCC together may hold at most 50 addresses.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**to** | **List[str]** | Addresses the email is sent to, e.g. anna@example.org. At least one is required. | 
**cc** | **List[str]** | Addresses copied in, visible to every recipient. | [optional] 
**bcc** | **List[str]** | Addresses copied in without the other recipients seeing them. | [optional] 

## Example

```python
from ElasticEmail.models.transactional_email_recipients import TransactionalEmailRecipients

# TODO update the JSON string below
json = "{}"
# create an instance of TransactionalEmailRecipients from a JSON string
transactional_email_recipients_instance = TransactionalEmailRecipients.from_json(json)
# print the JSON string representation of the object
print(TransactionalEmailRecipients.to_json())

# convert the object into a dict
transactional_email_recipients_dict = transactional_email_recipients_instance.to_dict()
# create an instance of TransactionalEmailRecipients from a dict
transactional_email_recipients_from_dict = TransactionalEmailRecipients.from_dict(transactional_email_recipients_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


