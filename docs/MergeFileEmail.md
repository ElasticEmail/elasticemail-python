# MergeFileEmail

An email sent separately to each recipient listed in a CSV file that is sent with it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**merge_file_name** | **str** | File name of the &#39;files&#39; part that holds the recipients: a CSV with a header row, the email address in the first column, and one column per merge field used in the content as {name}. Every other file is attached. | 
**content** | [**EmailContent**](EmailContent.md) |  | 
**options** | [**EmailOptions**](EmailOptions.md) |  | [optional] 

## Example

```python
from ElasticEmail.models.merge_file_email import MergeFileEmail

# TODO update the JSON string below
json = "{}"
# create an instance of MergeFileEmail from a JSON string
merge_file_email_instance = MergeFileEmail.from_json(json)
# print the JSON string representation of the object
print(MergeFileEmail.to_json())

# convert the object into a dict
merge_file_email_dict = merge_file_email_instance.to_dict()
# create an instance of MergeFileEmail from a dict
merge_file_email_from_dict = MergeFileEmail.from_dict(merge_file_email_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


