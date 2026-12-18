# EmailBodyPart

One part of an email's body.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content_type** | [**EmailBodyType**](EmailBodyType.md) |  | 
**content** | **str** | The part&#39;s content. | [optional] 
**charset** | **str** | Character set of the content, e.g. utf-8. Leave it out for the default. | [optional] 

## Example

```python
from ElasticEmail.models.email_body_part import EmailBodyPart

# TODO update the JSON string below
json = "{}"
# create an instance of EmailBodyPart from a JSON string
email_body_part_instance = EmailBodyPart.from_json(json)
# print the JSON string representation of the object
print(EmailBodyPart.to_json())

# convert the object into a dict
email_body_part_dict = email_body_part_instance.to_dict()
# create an instance of EmailBodyPart from a dict
email_body_part_from_dict = EmailBodyPart.from_dict(email_body_part_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


