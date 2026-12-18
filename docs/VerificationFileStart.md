# VerificationFileStart

Reference to verification work that has been accepted for asynchronous processing.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Identifier used to poll the verification file. | 
**state** | [**VerificationFileState**](VerificationFileState.md) |  | 

## Example

```python
from ElasticEmail.models.verification_file_start import VerificationFileStart

# TODO update the JSON string below
json = "{}"
# create an instance of VerificationFileStart from a JSON string
verification_file_start_instance = VerificationFileStart.from_json(json)
# print the JSON string representation of the object
print(VerificationFileStart.to_json())

# convert the object into a dict
verification_file_start_dict = verification_file_start_instance.to_dict()
# create an instance of VerificationFileStart from a dict
verification_file_start_from_dict = VerificationFileStart.from_dict(verification_file_start_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


