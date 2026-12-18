# BulkEmailRecipient

One recipient of a bulk email.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | The recipient&#39;s address, e.g. anna@example.org. | 
**fields** | [**List[EmailMergeField]**](EmailMergeField.md) | Merge fields for this recipient&#39;s copy, used in the content as {name}. A field named here wins over the content&#39;s shared Merge field of the same name. | [optional] 

## Example

```python
from ElasticEmail.models.bulk_email_recipient import BulkEmailRecipient

# TODO update the JSON string below
json = "{}"
# create an instance of BulkEmailRecipient from a JSON string
bulk_email_recipient_instance = BulkEmailRecipient.from_json(json)
# print the JSON string representation of the object
print(BulkEmailRecipient.to_json())

# convert the object into a dict
bulk_email_recipient_dict = bulk_email_recipient_instance.to_dict()
# create an instance of BulkEmailRecipient from a dict
bulk_email_recipient_from_dict = BulkEmailRecipient.from_dict(bulk_email_recipient_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


