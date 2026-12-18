# VerificationFileUpload

Counts discovered while accepting a verification file.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email_count** | **int** | Number of unique email addresses in the file. | 
**duplicate_email_count** | **int** | Number of duplicate address rows ignored by verification. | 

## Example

```python
from ElasticEmail.models.verification_file_upload import VerificationFileUpload

# TODO update the JSON string below
json = "{}"
# create an instance of VerificationFileUpload from a JSON string
verification_file_upload_instance = VerificationFileUpload.from_json(json)
# print the JSON string representation of the object
print(VerificationFileUpload.to_json())

# convert the object into a dict
verification_file_upload_dict = verification_file_upload_instance.to_dict()
# create an instance of VerificationFileUpload from a dict
verification_file_upload_from_dict = VerificationFileUpload.from_dict(verification_file_upload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


