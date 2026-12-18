# BulkEmail

An email sent separately to each recipient, each copy merged with that recipient's own fields, such as a newsletter.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**recipients** | [**List[BulkEmailRecipient]**](BulkEmailRecipient.md) | The recipients. Each gets an email of their own and does not see the others. | 
**content** | [**EmailContent**](EmailContent.md) |  | 
**options** | [**EmailOptions**](EmailOptions.md) |  | [optional] 

## Example

```python
from ElasticEmail.models.bulk_email import BulkEmail

# TODO update the JSON string below
json = "{}"
# create an instance of BulkEmail from a JSON string
bulk_email_instance = BulkEmail.from_json(json)
# print the JSON string representation of the object
print(BulkEmail.to_json())

# convert the object into a dict
bulk_email_dict = bulk_email_instance.to_dict()
# create an instance of BulkEmail from a dict
bulk_email_from_dict = BulkEmail.from_dict(bulk_email_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


