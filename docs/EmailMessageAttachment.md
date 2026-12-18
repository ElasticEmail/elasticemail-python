# EmailMessageAttachment

A file an email carried.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_name** | **str** | The file&#39;s name. | 
**content_type** | **str** | The file&#39;s content type, when known. | [optional] 
**size** | **int** | The file&#39;s size in bytes, when known. | [optional] 

## Example

```python
from ElasticEmail.models.email_message_attachment import EmailMessageAttachment

# TODO update the JSON string below
json = "{}"
# create an instance of EmailMessageAttachment from a JSON string
email_message_attachment_instance = EmailMessageAttachment.from_json(json)
# print the JSON string representation of the object
print(EmailMessageAttachment.to_json())

# convert the object into a dict
email_message_attachment_dict = email_message_attachment_instance.to_dict()
# create an instance of EmailMessageAttachment from a dict
email_message_attachment_from_dict = EmailMessageAttachment.from_dict(email_message_attachment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


