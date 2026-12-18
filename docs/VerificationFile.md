# VerificationFile

A verification file and its current state.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Identifier used by the file operations. | 
**file_name** | **str** | Original file name. | 
**source** | **str** | Extension of the uploaded file, without the dot. | 
**state** | [**VerificationFileState**](VerificationFileState.md) |  | 
**upload** | [**VerificationFileUpload**](VerificationFileUpload.md) |  | [optional] 
**date_added** | **datetime** | UTC time at which the file was uploaded. | 

## Example

```python
from ElasticEmail.models.verification_file import VerificationFile

# TODO update the JSON string below
json = "{}"
# create an instance of VerificationFile from a JSON string
verification_file_instance = VerificationFile.from_json(json)
# print the JSON string representation of the object
print(VerificationFile.to_json())

# convert the object into a dict
verification_file_dict = verification_file_instance.to_dict()
# create an instance of VerificationFile from a dict
verification_file_from_dict = VerificationFile.from_dict(verification_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


