# TransactionalEmail

An email to a few recipients who all see one another, such as a receipt or a password reset.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**recipients** | [**TransactionalEmailRecipients**](TransactionalEmailRecipients.md) |  | 
**content** | [**EmailContent**](EmailContent.md) |  | 
**options** | [**EmailOptions**](EmailOptions.md) |  | [optional] 

## Example

```python
from ElasticEmail.models.transactional_email import TransactionalEmail

# TODO update the JSON string below
json = "{}"
# create an instance of TransactionalEmail from a JSON string
transactional_email_instance = TransactionalEmail.from_json(json)
# print the JSON string representation of the object
print(TransactionalEmail.to_json())

# convert the object into a dict
transactional_email_dict = transactional_email_instance.to_dict()
# create an instance of TransactionalEmail from a dict
transactional_email_from_dict = TransactionalEmail.from_dict(transactional_email_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


