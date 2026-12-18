# EmailMergeField

A merge field: a value put into the content wherever {Name} appears.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The field&#39;s name, as the content uses it between braces, e.g. firstname for {firstname}. | 
**value** | **str** | The value put in its place. | [optional] 

## Example

```python
from ElasticEmail.models.email_merge_field import EmailMergeField

# TODO update the JSON string below
json = "{}"
# create an instance of EmailMergeField from a JSON string
email_merge_field_instance = EmailMergeField.from_json(json)
# print the JSON string representation of the object
print(EmailMergeField.to_json())

# convert the object into a dict
email_merge_field_dict = email_merge_field_instance.to_dict()
# create an instance of EmailMergeField from a dict
email_merge_field_from_dict = EmailMergeField.from_dict(email_merge_field_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


